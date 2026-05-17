
# DELHI METRO SIMULATOR WITH TWO MAJOR FEATURES:
# 1. METRO TIMINGS
# 2. JOURNEY PLANNER


def load_metro_file(filename):
    metro_lines = {}
    route_graph = {}
    station_to_line = {}
    

    file = open(filename, "r")
    for raw in file:
        raw = raw.strip()
        if raw == "" or raw.startswith("#"):
            continue

        data = raw.split(",")

        line_name = data[0].strip()
        number = data[1].strip()
        name = data[2].strip()
        nxt = data[3].strip()
        travel = int(data[4].strip())

        if line_name not in metro_lines:
            metro_lines[line_name] = []

        metro_lines[line_name].append({
            "no": number,
            "name": name,
            "next": nxt,
            "time": travel
        })

        station_to_line[name] = line_name

        if name not in route_graph:
            route_graph[name] = []

        if nxt != "END":
            route_graph[name].append({"to": nxt, "time": travel})

            if nxt not in route_graph:
                route_graph[nxt] = []
            route_graph[nxt].append({"to": name, "time": travel})

    file.close()
    return metro_lines, route_graph, station_to_line



# METRO RULES AS PER IN THE ASSIGNMENT

def metro_frequency(hour):
    if 8 <= hour <= 10:
        return 4
    if 17 <= hour <= 19:
        return 4
    return 8



# NEXT TRAIN TIME AS PER THE SCHEDULED BY THE PROGRAMMER (ME)

def next_train_time(time_str):
    h, m = map(int, time_str.split(":"))

    if h < 6 or h > 23:
        return None

    freq = metro_frequency(h)
    now = h * 60 + m
    first = 360  # 06:00

    passed = now - first
    remain = passed % freq

    if remain == 0:
        nxt = now
    else:
        nxt = now + (freq - remain)

    return nxt


def minutes_to_time(total):
    h = total // 60
    m = total % 60
    return str(h).zfill(2) + ":" + str(m).zfill(2)



# SHORTEST METRO ROUTE FOR TSKING LESS TIME TO TRAVEL FROM STATION TO ANOTHER. RATHER THERE ARE MORE THAN ONE ROUTE  

def find_shortest_path(graph, start, end):
    queue = [[start]]
    visited = set()

    while queue:
        path = queue.pop(0)
        last = path[-1]

        if last == end:
            return path

        if last in visited:
            continue

        visited.add(last)

        for next_stop in graph[last]:
            new = list(path)
            new.append(next_stop["to"])
            queue.append(new)

    return None



# TOTAL TIME FOR FULL TRAVEL JOURNEY AS PER THE INPUTS, OUTPUTS AND METRO_DATA TEXT FILE

def calculate_time(graph, path):
    total = 0
    for i in range(len(path) - 1):
        a = path[i]
        b = path[i + 1]
        for n in graph[a]:
            if n["to"] == b:
                total += n["time"]
                break
    return total



# FARE CALCULATION. I ASSUME 1 RS PER STATION , I CANT GET THE ACTUAL DATA.

def calculate_fare(path):
    return (len(path) - 1) * 1   # ₹1 per station



# TRANSFER FOR SHIFT THE METRO

def detect_transfer(path, station_line):
    first = station_line[path[0]]
    for st in path:
        if station_line[st] != first:
            return st
    return None



# FEATURE 1 — NEXT TRAIN + SUBSEQUENT TRAINS (NEXT AND NEXT METRO COMING TIME MENTION )

def show_metro_timings(line_name, station_name, time_now, station_line):
    if station_name not in station_line:
        print("Station not found.")
        return

    nxt = next_train_time(time_now)
    if nxt is None:
        print("Metro not running at this time.")
        return

    print("\nNext metro at:", minutes_to_time(nxt))

    # Show next 3 trains
    freq = metro_frequency(int(time_now.split(":")[0]))

    print("Subsequent metros at:", end=" ")

    times = []
    for i in range(1, 4):
        times.append(minutes_to_time(nxt + freq * i))

    print(", ".join(times))



# FEATURE 2 — JOURNEY PLANNER (THE WHOLE REQUIRED OUTPUT IN THE ASSIGNMENT I MENTION HERE )

def journey_planner(graph, station_line, src, dst, time_now):
    route = find_shortest_path(graph, src, dst)
    if route is None:
        print("No route found.")
        return

    transfer = detect_transfer(route, station_line)
    first_train = next_train_time(time_now)
    full_time = calculate_time(graph, route)
    final = first_train + full_time


    fare = calculate_fare(route)
    print("\nFare for this journey: ₹", fare)


    print("\nJourney Plan:")
    print("Start at", src, "(" + station_line[src] + ")")
    print("Next metro at", minutes_to_time(first_train))

    if transfer is not None:
        part1 = route[:route.index(transfer) + 1]
        t1 = calculate_time(graph, part1)

        print("Arrive at", transfer, "at", minutes_to_time(first_train + t1))
        print("Transfer to", station_line[transfer])

        nxt2 = next_train_time(minutes_to_time(first_train + t1))
        print("Next", station_line[transfer], "metro departs at", minutes_to_time(nxt2))

        part2 = route[route.index(transfer):]
        t2 = calculate_time(graph, part2)

        print("Arrive at", dst, "at", minutes_to_time(nxt2 + t2))
        print("Total travel time:", full_time, "minutes")

    else:
        print("Arrive at", dst, "at", minutes_to_time(final))
        print("Total travel time:", full_time, "minutes")



# MAIN PROGRAM IS MENTION BELOW WITH WHOLE MAIN LOGIC AND ALGORITHMS
def main():
    metro, graph, station_line = load_metro_file("metro_data.txt")

    print("\n--- DELHI METRO SYSTEM ---")
    print("1. Check next metro timing")
    print("2. Journey planner")
    choice = input("Choose option (1/2): ").strip()

    if choice == "1":
        line = input("Enter Line Name: ").strip()
        station = input("Enter Station Name: ").strip()
        time_now = input("Enter current time (HH:MM): ").strip()
        show_metro_timings(line, station, time_now, station_line)

    elif choice == "2":
        src = input("Enter Source Station: ").strip()
        dst = input("Enter Destination Station: ").strip()
        time_now = input("Enter start time (HH:MM): ").strip()
        journey_planner(graph, station_line, src, dst, time_now)

    else:
        print("Invalid option.")


main()
