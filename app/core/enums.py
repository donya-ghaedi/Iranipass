from enum import IntEnum


class OrderStatus(IntEnum):
    PENDING = 0
    PAID = 1
    PROCESSING = 2
    READY = 3
    COMPLETED = 4
    CANCELLED = 5
    REFUNDED = 6


class OrderItemStatus(IntEnum):
    PENDING = 0
    PROCESSING = 1
    DELIVERED = 2
    FAILED = 3
    CANCELLED = 4

class DiscountType(IntEnum):
    FIXED = 0     #تخفیف های مبلغی
    PERCENT = 1    # تخفیف های درصدی