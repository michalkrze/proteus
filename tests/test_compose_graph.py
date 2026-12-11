from langgraph.runtime import Runtime
from sqlalchemy.orm import Session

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
