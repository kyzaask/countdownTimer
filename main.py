import time

seconds = int(input("Enter time in seconds"))
## Ask user for seconds

print("Countdown starts...")

while seconds > 0:
    mins, secs = divmod(seconds, 60)
    ## divmod function returns (x//y , x%y)
    ## we convert the seconds to minutes and seconds
    ## divmod(125,60) = (2,5)

    timer = f"{mins:02d}:{secs:02d}"
    ## :02d → print the number with 2 digits (add leading zero if needed).
    ## mins = 2, secs = 5 => 02:05

    print(timer, end="\r")
    ## With end="\r" → moves the cursor back to the beginning of the line and overwrites the previous output.
    ## So instead of printing on a new line every time, it updates on the same line (like a real clock).

    time.sleep(1)  ## wait 1 second
    seconds -= 1   ## decrease seconds by 1 in every loop

print("Time's up!")
