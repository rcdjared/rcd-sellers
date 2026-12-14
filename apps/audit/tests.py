from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import AuditEvent
from .utils import record_audit_event


class AuditEventTests(TestCase):
    def test_event_is_recorded_with_actor_and_metadata(self):
        user = get_user_model().objects.create_user(
            "seller@example.com",
            "test-password",
            full_name="Seller One",
        )
        event = record_audit_event(
            actor=user,
            action="foundation.test",
            object_type="User",
            object_id=user.pk,
            metadata={"source": "test"},
        )
        self.assertEqual(AuditEvent.objects.count(), 1)
        self.assertEqual(event.metadata["source"], "test")

    def test_event_cannot_be_modified_or_deleted_through_model(self):
        event = AuditEvent.objects.create(action="test", object_type="Foundation")
        with self.assertRaises(ValueError):
            event.action = "changed"
            event.save()
        with self.assertRaises(ValueError):
            event.delete()
