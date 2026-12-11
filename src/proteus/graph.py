import uuid
from dataclasses import dataclass
from typing import NotRequired, TypedDict

from langgraph.graph import MessagesState
from langgraph.runtime import Runtime
from sqlalchemy.orm import Session

from proteus.compose_prompt import compose_robot_prompt
from proteus.exceptions import RobotMissingError
from proteus.models import Robot
from proteus.queries import create_compose_fields


@dataclass
class GraphContext:
    session: Session
    robot_id: uuid.UUID


class RobotState(MessagesState):
    system_prompt: NotRequired[str]
    active_trait_ids: NotRequired[list[uuid.UUID]]


class ComposePromptAndTraits(TypedDict):
    system_prompt: str
    active_trait_ids: list[uuid.UUID]


def compose(state: RobotState, runtime: Runtime[GraphContext]) -> ComposePromptAndTraits:
    session = runtime.context.session
    robot = session.get(Robot, runtime.context.robot_id)

    if robot is None:
        raise RobotMissingError(f"Robot {runtime.context.robot_id} not found")

    compose_fields = create_compose_fields(session, robot)
    prompt = compose_robot_prompt(compose_fields)

    return {"system_prompt": prompt, "active_trait_ids": [field.id for field in compose_fields]}
