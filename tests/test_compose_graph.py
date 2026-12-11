import uuid

import pytest
from langgraph.runtime import Runtime
from sqlalchemy.orm import Session

from proteus.exceptions import RobotMissingError
from proteus.graph import GraphContext, RobotState, compose
from proteus.models import Robot, RobotAddon, Trait


def test_compose_node_build_prompt_and_traits_dict_is_valid(
    session: Session, robot: Robot, base_trait: Trait, addon_trait: Trait, robot_addon: RobotAddon
) -> None:
    result = compose(
        state=RobotState(
            messages=[],
        ),
        runtime=Runtime(context=GraphContext(session=session, robot_id=robot.id)),
    )

    assert result["system_prompt"] == "\n".join([base_trait.content, addon_trait.content])
    assert set(result["active_trait_ids"]) == {base_trait.id, addon_trait.id}


def test_compose_node_rejects_unknown_robot(session: Session) -> None:
    robot_id = uuid.uuid7()

    state = RobotState(messages=[])
    runtime = Runtime(context=GraphContext(session=session, robot_id=robot_id))
    with pytest.raises(RobotMissingError, match=f"Robot {robot_id} not found"):
        compose(
            state=state,
            runtime=runtime,
        )
