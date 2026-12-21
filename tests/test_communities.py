# SPDX-FileCopyrightText: 2026 CESNET z.s.p.o
# SPDX-License-Identifier: MIT

"""Tests for the default communities permission policy."""

from __future__ import annotations

from invenio_communities.generators import CommunitySelfMember
from invenio_records_permissions.generators import SameAs

from oarepo_config.communities import DefaultCommunitiesPermissionPolicy


def test_members_may_update_and_leave_their_own_membership():
    """As in invenio core, a member may change (e.g. visibility) and delete (leave) their own membership."""
    policy = DefaultCommunitiesPermissionPolicy
    assert any(isinstance(g, CommunitySelfMember) for g in policy.can_members_update)
    assert isinstance(policy.can_members_delete, SameAs)
    assert policy.can_members_delete._delegated_permission_name == "can_members_update"
