from fastapi import APIRouter, HTTPException

from app.database import group_orders
from app.schemas.group_order import (
    GroupOrderResponse,
    JoinGroupOrderRequest,
    JoinGroupOrderResponse,
)

router = APIRouter(prefix="/group-orders", tags=["group-orders"])


@router.get("", response_model=list[GroupOrderResponse])
def list_group_orders():
    return group_orders


@router.post("/{order_id}/join", response_model=JoinGroupOrderResponse)
def join_group_order(order_id: int, request: JoinGroupOrderRequest):
    order = next((item for item in group_orders if item.id == order_id), None)
    if order is None:
        raise HTTPException(status_code=404, detail="Group order not found")

    # TODO: Validate deadline, duplicate participation, payment status, and capacity.
    # Current behavior intentionally does not mutate participant_ids so the API remains
    # visibly unfinished for progress-summary testing.
    return JoinGroupOrderResponse(
        order_id=order_id,
        user_id=request.user_id,
        status="pending-validation",
        note="Join request received, but validation is not implemented yet.",
    )
