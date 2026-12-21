# SPDX-FileCopyrightText: 2026 CESNET z.s.p.o
# SPDX-License-Identifier: MIT

"""Tests for the default communities permission policy."""

from __future__ import annotations

from invenio_administration.generators import Administration
from invenio_communities.generators import CommunityOwners, CommunitySelfMember
from invenio_records_permissions.generators import SameAs

from oarepo_config.communities import DefaultCommunitiesPermissionPolicy


def test_members_may_update_and_leave_their_own_membership():
    """As in invenio core, a member may change (e.g. visibility) and delete (leave) their own membership."""
    policy = DefaultCommunitiesPermissionPolicy
    assert any(isinstance(g, CommunitySelfMember) for g in policy.can_members_update)
    assert isinstance(policy.can_members_delete, SameAs)
    assert policy.can_members_delete._delegated_permission_name == "can_members_update"


def test_owners_and_administrators_may_delete_and_rename_a_community():
    """Owners and administrators update a community; delete, rename and purge follow can_update."""
    policy = DefaultCommunitiesPermissionPolicy
    assert {type(g) for g in policy.can_update} >= {CommunityOwners, Administration}
    for action in ("can_delete", "can_rename", "can_purge"):
        assert getattr(policy, action)._delegated_permission_name == "can_update"
