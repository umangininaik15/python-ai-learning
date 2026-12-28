
# Lesson 8 - Polymorphism Exercise

class EmailNotification:

    def send(self):
        print("Sending notification through Email")


class SMSNotification:

    def send(self):
        print("Sending notification through SMS")


class WhatsAppNotification:

    def send(self):
        print("Sending notification through WhatsApp")


# Create objects here
email = EmailNotification()
sms = SMSNotification()
whatsapp = WhatsAppNotification()

# Create a common function
def send_notification(notification):
    # Call the send() method here
    notification.send()


# Call the function with all three objects
send_notification(email)
send_notification(sms)
send_notification(whatsapp)