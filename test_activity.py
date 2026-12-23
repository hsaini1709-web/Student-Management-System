from activity_operations import add_activity

add_activity(2, "", "Reading books", "2026-12-10")
add_activity(2, "Reading", "", "2026-12-10")
add_activity(2, "Reading", "Reading books", "invalid-date")
add_activity(999, "Reading", "Reading books", "2026-12-10")
add_activity(2, "Reading", "Reading books", "2026-12-10")