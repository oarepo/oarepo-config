# SPDX-FileCopyrightText: 2026 CESNET z.s.p.o
# SPDX-License-Identifier: MIT

"""Configuration for collections."""

from __future__ import annotations

from .base import set_constants_in_caller


def configure_collections(
    enabled: bool = True,
    max_trees: int = 10,
    max_collections_per_tree: int = 100,
    community_slug: str | None = "global",
    global_enabled: bool = True,
) -> None:
    """Configure collections feature.

    Collections are curated, browsable subsets of a community's records.
    They are saved searches. Each collection stores a search query, and its records are whatever that query matches.
    A record is never added to a collection by hand.

    Collections are grouped into sections ("collection trees" in Invenio). A section is just a titled group
    and has no query of its own. Each collection in a section is a saved search and can have child collections,
    one level deep; a child collection matches only records that also match its parent's query.
    Sections belong to a community or they can be global - collections in the sections of the `community_slug`
    community are global, meaning they search the whole repository.

    Args:
        enabled: Whether collections are enabled in the repository. Defaults to True.
        max_trees: Maximum number of sections per community. 0 means unlimited. Defaults to 10.
        max_collections_per_tree: Maximum number of collections in one section.
            0 means unlimited. Defaults to 100.
        community_slug: Slug of the community holding global collections. Set to None if global collections
            are disabled. Defaults to `"global"`.
        global_enabled: Whether global collections are enabled. Defaults to True.

    Invenio configuration variables set:

    * `COMMUNITIES_COLLECTIONS_ENABLED` - the `enabled` above.
    * `COLLECTIONS_MAX_DEPTH` - the maximum depth allowed for collection hierarchy. Set to `1`.
    * `COLLECTIONS_MAX_TREES` - the `max_trees` above.
    * `COLLECTIONS_MAX_COLLECTIONS_PER_TREE` - the `max_collections_per_tree` above.
    * `COLLECTIONS_COMMUNITY_SLUG` - the `community_slug` above.
    * `COLLECTIONS_GLOBAL_ENABLED` - the `global_enabled` above.

    Example:
        ```python
        config.configure_collections()
        # or with custom settings:
        config.configure_collections(
            max_trees=5,
            max_collections_per_tree=50,
            global_enabled=False,
        )
        ```

    """
    if global_enabled and not community_slug:
        raise ValueError("Community slug is required for global collections.")
    if not global_enabled:
        community_slug = None
    COMMUNITIES_COLLECTIONS_ENABLED = enabled
    COLLECTIONS_MAX_DEPTH = 1
    COLLECTIONS_MAX_TREES = max_trees
    COLLECTIONS_MAX_COLLECTIONS_PER_TREE = max_collections_per_tree
    COLLECTIONS_COMMUNITY_SLUG = community_slug
    COLLECTIONS_GLOBAL_ENABLED = global_enabled
    set_constants_in_caller(locals())
