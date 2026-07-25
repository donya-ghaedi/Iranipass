from enum import IntEnum

#___________________________
#order
class OrderStatus(IntEnum):
    CART = 0      # سبد خرید

    PENDING = 1    # ثبت شده، منتظر پرداخت

    PAID = 2      # پرداخت موفق

    PROCESSING = 3      # در حال انجام

    READY = 4       # آماده تحویل

    COMPLETED = 5     # تحویل داده شده

    CANCELLED = 6      # لغو شده

    REFUNDED = 7      # وجه برگشت داده شده

#_________________________
#orderitem
class OrderItemStatus(IntEnum):
    PENDING = 0   # هنوز پردازش نشده
    #WAITING_FOR_ADMIN
    PROCESSING = 1   # در حال آماده‌سازی یا ارسال
    DELIVERED = 2   # خدمت یا محصول با موفقیت ارائه شده
    FAILED = 3      # انجام سفارش ناموفق بود
    CANCELLED = 4    # سفارش لغو شد

#__________________________
#copun
class DiscountType(IntEnum):
    FIXED = 0     #تخفیف های مبلغی
    PERCENT = 1    # تخفیف های درصدی


#___________________________
#paymenthistory
class PaymentStatus(IntEnum):
    PENDING = 0
    SUCCESS = 1
    FAILED = 2
    CANCELLED = 3    

class PaymentMethod(IntEnum):
    ZARINPAL = 0 # اگر درگاه های دیگری اضافه شد باید اضافه کنیم
    CARD_TO_CARD = 1 


#___________________________
#ticket
class TicketStatus(IntEnum):
    OPEN = 0
    ANSWERED = 1
    CLOSED = 2


class TicketPriority(IntEnum):
    LOW = 0
    NORMAL = 1
    HIGH = 2
    URGENT = 3


#____________________________
# log
   
class LogAction(IntEnum):
    CREATE = 0
    UPDATE = 1
    DELETE = 2
    LOGIN = 3
    LOGOUT = 4
    PASSWORD_CHANGED = 5
    PAYMENT = 6
    DOWNLOAD = 7


#________________________________
#reminder
class ReminderType(IntEnum):
    SITE = 0
    SMS = 1
    EMAIL = 2


class ReminderStatus(IntEnum):
    PENDING = 0
    SENT = 1
    FAILED = 2


#__________________________________
#OneTimePassword(sms)
class OtpPurpose(IntEnum):
    LOGIN = 0
    REGISTER = 1
    FORGOT_PASSWORD = 2
    CHANGE_PHONE = 3
    CHANGE_PASSWORD = 4
#__________________________________
#SMSType(sms)
class SmsType(IntEnum):
    NORMAL = 0
    OTP = 1

#______________________________
#sms status(sms)
class SmsStatus(IntEnum):
    PENDING = 0
    SENT = 1
    FAILED = 2

#______________________________
#file and log
class EntityType(IntEnum):
    USER = 0
    ORDER = 1
    SERVICE = 2
    TICKET = 3
    PAYMENT = 4
    FILE = 5

#______________________________
#notifications
class NotificationType(IntEnum):
    SYSTEM = 0
    ORDER = 1
    PAYMENT = 2
    TICKET = 3
    REMINDER = 4