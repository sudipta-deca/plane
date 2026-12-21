# Copyright (c) 2023-present Plane Software, Inc. and contributors
# SPDX-License-Identifier: AGPL-3.0-only
# See the LICENSE file for details.

import uuid

import pytest

from plane.bgtasks.issue_activities_task import format_activity_date, track_target_date


def _track(current_target_date, requested_target_date):
    activities = []
    track_target_date(
        requested_data={"target_date": requested_target_date},
        current_instance={"target_date": current_target_date},
        issue_id=uuid.uuid4(),
        project_id=uuid.uuid4(),
        workspace_id=uuid.uuid4(),
        actor_id=uuid.uuid4(),
        issue_activities=activities,
        epoch=1797836316,
    )
    return activities


@pytest.mark.unit
@pytest.mark.parametrize(
    "value, expected",
    [
        ("2027-01-15", "Jan 15, 2027"),
        ("2027-01-15T00:00:00Z", "Jan 15, 2027"),
        (None, None),
        ("", None),
        ("not-a-date", None),
    ],
)
def test_format_activity_date(value, expected):
    assert format_activity_date(value) == expected


@pytest.mark.unit
def test_track_target_date_formats_json_string_date():
    activities = _track(None, "2027-01-15")

    assert len(activities) == 1
    assert activities[0].comment == "updated the target date to Jan 15, 2027"
    assert activities[0].new_value == "2027-01-15"
    assert activities[0].old_value == ""


@pytest.mark.unit
def test_track_target_date_cleared():
    activities = _track("2027-01-15", None)

    assert len(activities) == 1
    assert activities[0].comment == "updated the target date to"
    assert activities[0].new_value == ""
