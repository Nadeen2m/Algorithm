"""Cairo Metro Route Finder using Dijkstra with a min-heap.
Times are assumptions, not official: 2 min per stop, 4 min per transfer."""
import heapq

STOP, TRANSFER = 2, 4

def names(text):
    return [s.strip() for s in text.split(",")]

LINES = {
 "Line 1": names("Helwan, Ain Helwan, Helwan University, Wadi Hof, Hadayek Helwan, El-Maasara, Tora El-Asmant, Kozzika, Tora El-Balad, Thakanat El-Maadi, Maadi, Hadayek El-Maadi, Dar El-Salam, El-Zahraa, Mar Girgis, El-Malek El-Saleh, Al-Sayeda Zeinab, Saad Zaghloul, Sadat, Nasser, Orabi, Al-Shohadaa, Ghamra, El-Demerdash, Manshiet El-Sadr, Kobri El-Qobba, Hammamat El-Qobba, Saray El-Qobba, Hadayeq El-Zaitoun, Helmeyet El-Zaitoun, El-Matareyya, Ain Shams, Ezbet El-Nakhl, El-Marg, New El-Marg"),
 "Line 2": names("Shubra El-Kheima, Koliet El-Zeraa, Mezallat, Khalafawy, St. Teresa, Rod El-Farag, Massara, Al-Shohadaa, Attaba, Mohamed Naguib, Sadat, Opera, Dokki, El-Bohooth, Cairo University, Faisal, Giza, Omm El-Misryeen, Sakiat Mekki, El-Mounib"),
 "Line 3": names("Adly Mansour, El-Haykestep, Omar Ibn El-Khattab, Qobaa, Hesham Barakat, El-Nozha, Nadi El-Shams, Alf Maskan, Heliopolis, Haroun, Al-Ahram, Koleyet El-Banat, Stadium, Fair Zone, Abbassia, Abdou Pasha, El-Geish, Bab El-Shaaria, Attaba, Nasser, Maspero, Safaa Hegazy, Kit Kat"),
}
BRANCHES = [
 names("Kit Kat, Sudan, Imbaba, El-Bohy, El-Qawmia, Ring Road, Rod El-Farag Axis"),
 names("Kit Kat, Tawfikia, Wadi El-Nil, Gamat El-Dowal, Boulak El-Dakrour, Cairo University"),
]

def build_graph():
    graph, at = {}, {}
    def link(a, b, w):
        graph.setdefault(a, []).append((b, w))
        graph.setdefault(b, []).append((a, w))
    segments = list(LINES.items()) + [("Line 3", b) for b in BRANCHES]
    for line, stations in segments:
        for a, b in zip(stations, stations[1:]):
            link((a, line), (b, line), STOP)
        for s in stations:
            at.setdefault(s, set()).add(line)
    for s, lines in at.items():
        ls = sorted(lines)
        for i, x in enumerate(ls):
            for y in ls[i+1:]:
                link((s, x), (s, y), TRANSFER)
    return graph, at

GRAPH, STATIONS = build_graph()

def find_route(start, end):
    """Return (minutes, [(station, line), ...])."""
    heap = [(0, (start, l), [(start, l)]) for l in STATIONS[start]]
    heapq.heapify(heap)
    done = set()
    while heap:
        time, node, path = heapq.heappop(heap)
        if node[0] == end:
            return time, path
        if node in done:
            continue
        done.add(node)
        for nxt, w in GRAPH[node]:
            if nxt not in done:
                heapq.heappush(heap, (time + w, nxt, path + [nxt]))
    return None

def ask(prompt):
    while True:
        text = input(prompt).strip().lower()
        exact = [s for s in STATIONS if s.lower() == text]
        found = exact or [s for s in STATIONS if text and text in s.lower()]
        if len(found) == 1:
            return found[0]
        print("  Did you mean:", ", ".join(sorted(found)) if found else "no match, try again")

if __name__ == "__main__":
    start, end = ask("From: "), ask("To: ")
    time, path = find_route(start, end)
    line = path[0][1]
    print(f"\nStart on {line}")
    for station, l in path:
        if l != line:
            print(f"  >> Change to {l}")
            line = l
        else:
            print(f"  {station}")
    print(f"\nStops: {len({s for s, _ in path}) - 1}, about {time} minutes")
