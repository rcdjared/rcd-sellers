from .models import AuditEvent


def record_audit_event(*, actor=None, action, object_type, object_id="", metadata=None):
    return AuditEvent.objects.create(
        actor=actor,
        action=action,
        object_type=object_type,
        object_id=str(object_id),
        metadata=metadata or {},
    )
