# SPDX-FileCopyrightText: 2026 CESNET z.s.p.o
# SPDX-License-Identifier: MIT

"""Tests for the default RDM workflow permissions."""

from __future__ import annotations

from oarepo_requests.services.permissions.generators import RequestActive

from oarepo_config.workflows.simplified.workflow_permissions import DefaultRDMWorkflowPermissions


def test_published_record_can_be_deleted_only_from_a_request():
    """A published record is deletable only inside an active (delete_published_record) request."""
    published = [g for g in DefaultRDMWorkflowPermissions.can_delete if g.state == ["published"]]
    assert len(published) == 1
    assert [type(g) for g in published[0].then_] == [RequestActive]
