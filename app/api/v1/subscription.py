from fastapi import APIRouter, status
from sqlalchemy import select

from app.api.v1.users import CurrentUser
from app.core.database import DbSession
from app.models import PaymentItem
from app.models.enums import PaymentItemType
from app.schemas.subscription import SubscriptionRequest, SubscriptionResponse

router = APIRouter(prefix="/subscriptions", tags=["Subscriptions"])

#add a new subscription
@router.post(
    "/add",
    response_model=SubscriptionResponse,
    status_code=status.HTTP_201_CREATED,
)
def add_subscription(
    request: SubscriptionRequest,
    db: DbSession,
    current_user: CurrentUser,
) -> PaymentItem:

    new_subscription = PaymentItem(
        user_id=current_user.id,
        item_type=PaymentItemType.SUBSCRIPTION.value,
        name=request.name,
        amount=request.amount,
        currency=request.currency,
        recurrence=request.recurrence.value,
        next_due_date=request.next_due_date,
        notes=request.notes,
    )

    db.add(new_subscription)
    db.commit()
    db.refresh(new_subscription)

    return new_subscription

#get all subscriptions for the current user
@router.get(
    "/all",
    response_model=list[SubscriptionResponse],
)
def list_subscriptions(
    db: DbSession,
    current_user: CurrentUser,
) -> list[PaymentItem]:
    statement = (
        select(PaymentItem)
        .where(
            PaymentItem.user_id == current_user.id,
            PaymentItem.item_type == PaymentItemType.SUBSCRIPTION.value,
        )
        .order_by(PaymentItem.next_due_date)
    )
    subscriptions = db.execute(statement).scalars().all()
    return subscriptions
