times = "1h 45m,360s,25m,30m 120s,2h 60s"

times_without_space = times.replace(" ", ",")
#    print(times_without_space)
times_splited = times_without_space.split(",")
#    print(times_splited)
minutes_counted = 0

for time in times_splited:
    if "h" in time:
        new_time = time.replace("h", "")
        minutes_counted += int(new_time) * 60
    elif "s" in time:
        new_time = time.replace("s", "")
        minutes_counted += int(new_time) / 60
    else:
        new_time = time.replace("m", "")
        minutes_counted += int(new_time)

print(int(minutes_counted))