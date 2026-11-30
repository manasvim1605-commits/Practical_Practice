
import threading
import time

# First Thread Function
def numbers():
    print("Current Thread:", threading.current_thread().name)

    for i in range(1, 6):
        print("Number:", i)
        time.sleep(1)


# Second Thread Function
def letters():
    print("Current Thread:", threading.current_thread().name)

    for ch in "ABCDE":
        print("Letter:", ch)
        time.sleep(1)


# Creating Thread Objects
t1 = threading.Thread(target=numbers, name="NumberThread")
t2 = threading.Thread(target=letters, name="LetterThread")


# Starting Threads
t1.start()
t2.start()


# Waiting for Threads to Complete
t1.join()
t2.join()


print("Main Program Completed")
