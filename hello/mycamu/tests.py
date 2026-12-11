from django.test import TestCase


class SchedulePageTests(TestCase):
    def test_schedule_routes_render_weekly_timetable(self):
        for route in ('/', '/login/'):
            with self.subTest(route=route):
                response = self.client.get(route)

                self.assertEqual(response.status_code, 200)
                self.assertTemplateUsed(response, 'mycamu/login.html')
                self.assertContains(response, 'Weekly timetable')
