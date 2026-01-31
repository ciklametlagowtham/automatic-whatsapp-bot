
import pywhatkit as kit
print("welcome to automative message sender!!!")
phone_number = str(input("Enter the number whom you want to send the message:"))
message = input('Enter the message you want to send')
hour = int(input('Enter the hour:'))
minute = int(input("Enter the minute"))
kit.sendwhatmsg(phone_number,message,hour,minute)