"""
API tests. Run with:

    SECRET_KEY=test python manage.py test

(SECRET_KEY is read from the environment by settings.py; any value works.)
"""
import os
import runpy
from datetime import date
from pathlib import Path
from unittest import mock

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.db import OperationalError
from django.test import override_settings
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase

from portfolio.models import PROJECT_TRACKS, ContactMessage, Experience, Profile, Project, Skill

SETTINGS_PATH = Path(__file__).resolve().parent.parent / 'portfolio_api' / 'settings.py'
NETLIFY = 'https://anel-graph.netlify.app'


def make_project(title='Project', **overrides):
    values = dict(
        title=title, description='A description.', category='web_app',
        tech_stack=['Python'], date_built=date(2026, 1, 1),
    )
    values.update(overrides)
    return Project.objects.create(**values)


CONFIG_VARS = (
    'ALLOWED_HOSTS', 'CORS_ALLOWED_ORIGINS', 'CSRF_TRUSTED_ORIGINS',
    'RENDER_EXTERNAL_HOSTNAME', 'DATABASE_URL', 'DATABASE_SSL_REQUIRE',
)


def load_settings(**env):
    """
    Execute settings.py in isolation and return its globals.

    Every setting-related env var is cleared first, so results never depend on
    the machine running the tests; only the vars passed in `env` are set.
    """
    base = {'SECRET_KEY': 'test', 'DEBUG': 'False'}
    base.update(env)
    with mock.patch.dict(os.environ, base, clear=False):
        for name in CONFIG_VARS:
            if name not in env:
                os.environ.pop(name, None)
        return runpy.run_path(str(SETTINGS_PATH))


# ─── health ───────────────────────────────────────────────────────────────────

class HealthTests(APITestCase):
    def test_ok_when_database_reachable(self):
        res = self.client.get(reverse('health'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json(), {'status': 'ok', 'database': 'ok'})
        self.assertEqual(res['Cache-Control'], 'no-store')

    def test_503_when_database_down(self):
        with mock.patch('portfolio.views.connection') as conn:
            conn.cursor.side_effect = OperationalError('connection refused')
            res = self.client.get(reverse('health'))
        self.assertEqual(res.status_code, status.HTTP_503_SERVICE_UNAVAILABLE)
        self.assertEqual(res.json(), {'status': 'degraded', 'database': 'unavailable'})

    def test_requires_no_authentication(self):
        self.client.credentials(HTTP_AUTHORIZATION='Token not-a-real-token')
        self.assertEqual(self.client.get(reverse('health')).status_code, 200)


# ─── profile ──────────────────────────────────────────────────────────────────

class ProfileTests(APITestCase):
    def test_404_not_empty_200_when_no_profile(self):
        self.assertEqual(self.client.get(reverse('profile')).status_code, 404)

    def test_returns_profile(self):
        Profile.objects.create(
            name='Seppo Anel', headline='SOC Analyst', bio='Bio',
            location='Buea, Cameroon', email='a@example.com',
        )
        res = self.client.get(reverse('profile'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json()['name'], 'Seppo Anel')
        self.assertTrue(res.json()['available_for_work'])


# ─── projects ─────────────────────────────────────────────────────────────────

class ProjectApiTests(APITestCase):
    def test_empty_list_is_200_with_pagination_envelope(self):
        res = self.client.get(reverse('project-list'))
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res.json(), {'count': 0, 'next': None, 'previous': None, 'results': []})

    def test_project_contract_fields(self):
        make_project('One')
        item = self.client.get(reverse('project-list')).json()['results'][0]
        self.assertEqual(set(item), {
            'id', 'title', 'description', 'category', 'category_display', 'tech_stack', 'tracks',
            'live_url', 'github_url', 'date_built', 'featured', 'order',
        })
        self.assertNotIn('is_published', item)  # drafts flag stays admin-only

    def test_unpublished_projects_are_hidden(self):
        make_project('Public')
        draft = make_project('Draft', is_published=False)
        titles = [p['title'] for p in self.client.get(reverse('project-list')).json()['results']]
        self.assertEqual(titles, ['Public'])
        self.assertEqual(
            self.client.get(reverse('project-detail', args=[draft.pk])).status_code, 404)

    def test_category_filter(self):
        make_project('Web', category='web_app')
        make_project('Api', category='api')
        make_project('Tool', category='tool')
        for category, expected in (('web_app', 'Web'), ('api', 'Api'), ('tool', 'Tool')):
            res = self.client.get(reverse('project-list'), {'category': category})
            self.assertEqual([p['title'] for p in res.json()['results']], [expected])

    def test_featured_filter(self):
        make_project('Featured', featured=True)
        make_project('Plain')
        res = self.client.get(reverse('project-list'), {'featured': 'true'})
        self.assertEqual([p['title'] for p in res.json()['results']], ['Featured'])

    def test_ordered_by_order_then_newest(self):
        make_project('Later', order=2)
        make_project('First-old', order=1, date_built=date(2024, 1, 1))
        make_project('First-new', order=1, date_built=date(2026, 1, 1))
        titles = [p['title'] for p in self.client.get(reverse('project-list')).json()['results']]
        self.assertEqual(titles, ['First-new', 'First-old', 'Later'])

    def test_search(self):
        make_project('Suricata pipeline')
        make_project('Blog')
        res = self.client.get(reverse('project-list'), {'search': 'suricata'})
        self.assertEqual([p['title'] for p in res.json()['results']], ['Suricata pipeline'])


class SkillAndExperienceApiTests(APITestCase):
    def test_skills_list(self):
        Skill.objects.create(name='Bash', category='tools', proficiency='advanced')
        res = self.client.get(reverse('skill-list'))
        self.assertEqual(res.status_code, 200)
        row = res.json()['results'][0]
        self.assertEqual(row['name'], 'Bash')
        self.assertEqual(row['category_display'], 'Tools & DevOps')
        self.assertEqual(row['proficiency_display'], 'Advanced')

    def test_experience_list_newest_first(self):
        Experience.objects.create(role='Old', company='A', start_date=date(2022, 1, 1), description='x')
        Experience.objects.create(role='New', company='B', start_date=date(2026, 1, 1), description='x',
                                  is_current=True)
        roles = [e['role'] for e in self.client.get(reverse('experience-list')).json()['results']]
        self.assertEqual(roles, ['New', 'Old'])


# ─── contact + admin access ───────────────────────────────────────────────────

class ContactTests(APITestCase):
    def setUp(self):
        from django.core.cache import cache
        cache.clear()   # the contact throttle counts per IP in the cache

    def test_public_can_submit(self):
        res = self.client.post(reverse('contact'), {
            'name': 'Ada', 'email': 'ada@example.com', 'message': 'Hello, interested in a contract.',
        }, format='json')
        self.assertEqual(res.status_code, 201)
        self.assertEqual(ContactMessage.objects.count(), 1)

    def test_short_message_rejected(self):
        res = self.client.post(reverse('contact'), {
            'name': 'Ada', 'email': 'ada@example.com', 'message': 'hi',
        }, format='json')
        self.assertEqual(res.status_code, 400)
        self.assertEqual(ContactMessage.objects.count(), 0)

    def test_submit_triggers_email_with_reply_to(self):
        with mock.patch('portfolio.views.notify_new_message') as notify:
            self.client.post(reverse('contact'), {
                'name': 'Ada', 'email': 'ada@example.com', 'message': 'Hello, interested in a contract.',
            }, format='json')
        notify.assert_called_once()
        from portfolio.notifications import build_payload
        with override_settings(CONTACT_TO_EMAIL='me@example.com', CONTACT_FROM_EMAIL='Site <a@b.c>'):
            payload = build_payload(notify.call_args[0][0])
        self.assertEqual(payload['to'], ['me@example.com'])
        self.assertEqual(payload['reply_to'], 'ada@example.com')

    def test_email_failure_never_breaks_submit(self):
        with override_settings(RESEND_API_KEY='k', CONTACT_TO_EMAIL='me@example.com'), \
             mock.patch('portfolio.notifications.urllib.request.urlopen', side_effect=OSError('down')):
            from portfolio.notifications import _send
            self.assertFalse(_send({'to': ['me@example.com']}))

    def test_unconfigured_email_is_skipped(self):
        from portfolio.notifications import _send
        with override_settings(RESEND_API_KEY='', CONTACT_TO_EMAIL=''):
            self.assertFalse(_send({}))

    def test_contact_is_rate_limited(self):
        with mock.patch('portfolio.views.notify_new_message'):
            codes = [self.client.post(reverse('contact'), {
                'name': 'Bot', 'email': 'b@example.com', 'message': 'spam spam spam spam',
            }, format='json').status_code for _ in range(7)]
        self.assertEqual(codes[:5], [201] * 5)
        self.assertEqual(codes[5], 429)

    def test_public_cannot_read_messages(self):
        res = self.client.get(reverse('admin-message-list'))
        self.assertIn(res.status_code, (401, 403))


class AdminAccessTests(APITestCase):
    def setUp(self):
        User = get_user_model()
        self.staff = User.objects.create_user('admin', password='pw-12345!', is_staff=True)
        self.visitor = User.objects.create_user('visitor', password='pw-12345!')

    def test_anonymous_and_non_staff_are_blocked(self):
        self.assertIn(self.client.get(reverse('admin-project-list')).status_code, (401, 403))
        self.client.force_authenticate(self.visitor)
        self.assertEqual(self.client.get(reverse('admin-project-list')).status_code, 403)

    def test_staff_sees_drafts_and_can_create(self):
        make_project('Draft', is_published=False)
        self.client.force_authenticate(self.staff)
        listing = self.client.get(reverse('admin-project-list')).json()
        self.assertEqual(listing['count'], 1)
        res = self.client.post(reverse('admin-project-list'), {
            'title': 'New', 'description': 'd', 'category': 'api',
            'tech_stack': ['Django'], 'date_built': '2026-02-01',
        }, format='json')
        self.assertEqual(res.status_code, 201)

    def test_tracks_are_validated_and_deduplicated(self):
        self.client.force_authenticate(self.staff)
        payload = {
            'title': 'Tagged', 'description': 'd', 'category': 'tool',
            'tech_stack': ['Python'], 'date_built': '2026-02-01',
        }
        ok = self.client.post(reverse('admin-project-list'),
                              {**payload, 'tracks': ['security', 'automation', 'security']},
                              format='json')
        self.assertEqual(ok.status_code, 201)
        self.assertEqual(ok.json()['tracks'], ['security', 'automation'])
        bad = self.client.post(reverse('admin-project-list'),
                               {**payload, 'title': 'Bad', 'tracks': ['marketing']}, format='json')
        self.assertEqual(bad.status_code, 400)
        self.assertIn('tracks', bad.json())

    def test_tracks_default_to_empty_list_in_public_api(self):
        make_project('Untagged')
        item = self.client.get(reverse('project-list')).json()['results'][0]
        self.assertEqual(item['tracks'], [])

    def test_login_endpoint_returns_token(self):
        res = self.client.post('/api/auth/login/', {'username': 'admin', 'password': 'pw-12345!'},
                               format='json')
        self.assertEqual(res.status_code, 200)
        self.assertIn('token', res.json())

    def test_admin_profile_404_when_missing(self):
        self.client.force_authenticate(self.staff)
        self.assertEqual(self.client.get(reverse('admin-profile')).status_code, 404)


# ─── CORS (the usual reason a deployed frontend shows an empty site) ──────────

@override_settings(CORS_ALLOWED_ORIGINS=[NETLIFY])
class CorsTests(APITestCase):
    def test_allowed_origin_gets_header(self):
        res = self.client.get(reverse('project-list'), HTTP_ORIGIN=NETLIFY)
        self.assertEqual(res['Access-Control-Allow-Origin'], NETLIFY)

    def test_unknown_origin_gets_no_header(self):
        res = self.client.get(reverse('project-list'), HTTP_ORIGIN='https://evil.example')
        self.assertNotIn('Access-Control-Allow-Origin', res)

    def test_preflight_for_authorized_request(self):
        res = self.client.options(
            reverse('admin-project-list'), HTTP_ORIGIN=NETLIFY,
            HTTP_ACCESS_CONTROL_REQUEST_METHOD='GET',
            HTTP_ACCESS_CONTROL_REQUEST_HEADERS='authorization,content-type',
        )
        self.assertEqual(res.status_code, 200)
        self.assertEqual(res['Access-Control-Allow-Origin'], NETLIFY)


# ─── settings helpers ─────────────────────────────────────────────────────────

class SettingsTests(APITestCase):
    def test_render_hostname_is_allowed_automatically(self):
        conf = load_settings(RENDER_EXTERNAL_HOSTNAME='portfolio-api-x81w.onrender.com')
        self.assertIn('portfolio-api-x81w.onrender.com', conf['ALLOWED_HOSTS'])
        self.assertIn('localhost', conf['ALLOWED_HOSTS'])

    def test_env_lists_are_normalised(self):
        conf = load_settings(
            ALLOWED_HOSTS=' api.example.com , ,',
            CORS_ALLOWED_ORIGINS='https://a.app/, https://b.app ,',
        )
        self.assertEqual(conf['ALLOWED_HOSTS'], ['api.example.com'])
        self.assertEqual(conf['CORS_ALLOWED_ORIGINS'], ['https://a.app', 'https://b.app'])

    def test_production_frontend_allowed_by_default(self):
        conf = load_settings()
        self.assertIn(NETLIFY, conf['CORS_ALLOWED_ORIGINS'])

    def test_database_url_is_used_with_health_checks(self):
        conf = load_settings(DATABASE_URL='postgresql://u:p@db.example.com:5432/app')
        db = conf['DATABASES']['default']
        self.assertEqual(db['HOST'], 'db.example.com')
        self.assertTrue(db['CONN_HEALTH_CHECKS'])


# ─── seeding ──────────────────────────────────────────────────────────────────

class SeedCommandTests(APITestCase):
    def seed(self, *args):
        call_command('seed_portfolio', *args, stdout=mock.MagicMock())

    def test_seeds_everything_once(self):
        self.seed()
        self.assertEqual(Profile.objects.count(), 1)
        self.assertEqual(Project.objects.count(), 9)
        self.assertEqual(Skill.objects.count(), 24)
        self.assertEqual(Experience.objects.count(), 4)

    def test_is_idempotent(self):
        self.seed()
        self.seed()
        self.assertEqual(
            (Profile.objects.count(), Project.objects.count(),
             Skill.objects.count(), Experience.objects.count()),
            (1, 9, 24, 4),
        )

    def test_plain_seed_adds_a_missing_project_and_keeps_edits(self):
        self.seed()
        Project.objects.filter(title='SOC Alert Triage Tool').delete()
        Project.objects.filter(title='Python Security Toolkit').update(description='Edited by owner')
        self.seed()
        self.assertEqual(Project.objects.count(), 9)
        triage = Project.objects.get(title='SOC Alert Triage Tool')
        self.assertEqual(triage.github_url, 'https://github.com/Aceknight4/soc-alert-triage')
        self.assertEqual(
            Project.objects.get(title='Python Security Toolkit').description, 'Edited by owner')

    def test_if_empty_skips_when_content_exists(self):
        make_project('Mine')
        self.seed('--if-empty')
        self.assertEqual(Project.objects.count(), 1)
        self.assertFalse(Profile.objects.exists())

    def test_keeps_dashboard_edits_unless_forced(self):
        self.seed()
        Project.objects.filter(title='Python Security Toolkit').update(description='Edited by owner')
        self.seed()
        self.assertEqual(
            Project.objects.get(title='Python Security Toolkit').description, 'Edited by owner')
        self.seed('--force')
        self.assertNotEqual(
            Project.objects.get(title='Python Security Toolkit').description, 'Edited by owner')

    def test_security_and_automation_projects_come_first(self):
        self.seed()
        results = self.client.get(reverse('project-list')).json()['results']
        self.assertEqual(results[0]['title'], 'Honeypot Lab & SIEM Detection Pipeline')
        self.assertEqual({p['category'] for p in results[:4]}, {'tool'})

    def test_every_seeded_project_has_valid_tracks(self):
        self.seed()
        for project in Project.objects.all():
            self.assertTrue(project.tracks, project.title)
            self.assertTrue(set(project.tracks) <= set(PROJECT_TRACKS), project.title)

    def test_full_stack_apps_are_not_tagged_security(self):
        self.seed()
        cms = Project.objects.get(title='Developer Portfolio CMS')
        self.assertEqual(cms.tracks, ['fullstack'])

    def test_brief_skills_present(self):
        self.seed()
        names = set(Skill.objects.values_list('name', flat=True))
        self.assertTrue({'Bash', 'Cybersecurity'} <= names)
