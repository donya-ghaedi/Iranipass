"""Permission names used by the currently implemented authorization layer."""


class Permissions:
    USERS_VIEW = "users.view"
    USERS_MANAGE = "users.manage"
    USERS_CHANGE_ROLE = "users.change_role"
    USERS_CHANGE_STATUS = "users.change_status"

    ALL = frozenset(
        {
            USERS_VIEW,
            USERS_MANAGE,
            USERS_CHANGE_ROLE,
            USERS_CHANGE_STATUS,
        }
    )
