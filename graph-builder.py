# grep -E 'vl-travel-route__stop-name|vl-line__number' vl.html | sed 's/^\s*//g' | cut -d">" -f2 | cut -d"<" -f1 | he --decode >> lines.txt
from pprint import pprint
from itertools import combinations

f = open("./lines.txt", "r")

current_line = ""
lines = dict()

lines_visiting_stops = dict()

for line in f:
    ls = line.strip()
    if ls == "":
        # The line concludes.
        current_line = ""
        continue
    elif ls.isdigit():
        # A new line starts.
        current_line = ls
    else:
        if not current_line in lines:
            lines[current_line] = []
        lines[current_line].append(ls)
        if not ls in lines_visiting_stops:
            lines_visiting_stops[ls] = set([current_line])
        else:
            lines_visiting_stops[ls].add(current_line)


f.close()

# pprint(lines_visiting_stops)

# pprint(lines)
# print(total_unique_stops.__len__())

# Now, we have the stops in order on all the lines.
# We will now iterate over all the lines and connect the stops with one connection.


def sort_stop_connections(stop):
    return len(lines_visiting_stops[stop])


def filter_no_connection_stops(stop):
    if len(lines_visiting_stops[stop]) > 1:
        return True
    else:
        return False


connections = dict()

for line in lines:
    for connection in combinations(lines[line], 2):
        if not connection[0] in connections:
            connections[connection[0]] = []
        if not connection[1] in connections:
            connections[connection[1]] = []
        connections[connection[0]].append(connection[1])
        connections[connection[1]].append(connection[0])


def wayfind(current_route, end_stop, max_depth):
    print(f"Trace: wayfind({current_route}, {end_stop}, {max_depth})")
    if max_depth == 0:
        print("Error in wayfinding: max depth exceeded")
        print("Returning: ", [])
        return []
    print(f"Log: finding route from {current_route[-1]} to {end_stop}")
    # We find all stops that actually have connections at all.
    nonstop_connection_stops = list(
        filter(
            filter_no_connection_stops,
            sorted(
                connections[current_route[-1]], key=sort_stop_connections, reverse=True
            ),
        )
    )
    nonstop_stops = connections[current_route[-1]]
    if end_stop in nonstop_stops:
        print(
            f"Log: end stop is in nonstop connections, full route is {current_route + [end_stop]}"
        )
        print("Returning: ", current_route + [end_stop])
        return current_route + [end_stop]
    else:
        print(f"{end_stop} was not found in {nonstop_stops}")
        for conn in nonstop_connection_stops:
            res = wayfind(current_route + [conn], end_stop, max_depth - 1)
            if res != []:
                print("Returning: ", res)
                return res
            else:
                print("Error in wayfind: propagating...")
                print("Returning: ", [])
                return []


print(wayfind(["Irsta"], "Apalby", 3))
print(wayfind(["Panko V"], "Hornsvik", 5))
