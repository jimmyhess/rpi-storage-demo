#!/usr/bin/env python3
"""Build data/inventory.json for the RPI storage demo.

Vacancies are a fixed example so the maps stay the same between builds.
Rates are the published size prices already on file for this company.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SIZES = {
    "5x10": {"w": 5, "d": 10, "sqft": 50, "label": "5 × 10", "group": "indoor", "fits": "About the floor of a walk-in closet. Boxes, a dresser, a bicycle, and seasonal clothes."},
    "10x10": {"w": 10, "d": 10, "sqft": 100, "label": "10 × 10", "group": "indoor", "fits": "A bedroom of furniture. A mattress and frame, a dresser, a few chairs, and a stack of boxes."},
    "10x15": {"w": 10, "d": 15, "sqft": 150, "label": "10 × 15", "group": "indoor", "fits": "A studio or a large bedroom. A sofa, a mattress, and boxes, with room to walk."},
    "10x20": {"w": 10, "d": 20, "sqft": 200, "label": "10 × 20", "group": "indoor", "fits": "Furniture from a one-bedroom apartment, or a small business's extra stock."},
    "10x25": {"w": 10, "d": 25, "sqft": 250, "label": "10 × 25", "group": "indoor", "fits": "A one-bedroom apartment, plus bulky pieces such as a table or a few appliances."},
    "12x20": {"w": 12, "d": 20, "sqft": 240, "label": "12 × 20", "group": "indoor", "fits": "Close to a 10 × 20, with a wider aisle so furniture does not have to be stacked as tight."},
    "12x25": {"w": 12, "d": 25, "sqft": 300, "label": "12 × 25", "group": "indoor", "fits": "Furniture from a two-bedroom apartment, if you leave a center aisle."},
    "12x30": {"w": 12, "d": 30, "sqft": 360, "label": "12 × 30", "group": "indoor", "fits": "Furniture from a two-bedroom home, or a small contractor's tools and materials."},
    "20x20": {"w": 20, "d": 20, "sqft": 400, "label": "20 × 20", "group": "indoor", "fits": "A garage-sized floor. Furniture from a small house, with room to walk between the rows."},
    "20x30": {"w": 20, "d": 30, "sqft": 600, "label": "20 × 30", "group": "indoor", "fits": "The largest indoor unit. A house worth of furniture, packed in rows."},
    "10x40": {"w": 10, "d": 40, "sqft": 400, "label": "10 × 40", "group": "rv", "fits": "An outdoor stall about 40 feet long and 10 feet wide. A boat, a trailer, or a shorter camper."},
    "11x40": {"w": 11, "d": 40, "sqft": 440, "label": "11 × 40", "group": "rv", "fits": "A slightly wider outdoor stall, about 40 feet long."},
    "12x40": {"w": 12, "d": 40, "sqft": 480, "label": "12 × 40", "group": "rv", "fits": "An outdoor stall about 40 feet long and 12 feet wide, for a wider boat or motorhome."},
    "12x60": {"w": 12, "d": 60, "sqft": 720, "label": "12 × 60", "group": "rv", "fits": "The longest stall, about 60 feet long and 12 feet wide."},
}

# open_every: lower means more open doors. Holds are sparse on purpose.
FACILITIES = [
    {
        "id": "spring-mills",
        "name": "Spring Mills",
        "full": "Spring Mills Storage",
        "street": "254 T.J. Jackson Drive",
        "city": "Falling Waters, WV 25419",
        "area": "Northern Berkeley County",
        "countLabel": "Over 400 units",
        "pinX": 48,
        "pinY": 34,
        "summary": "Drive up to the door. A manager is here on weekdays, and the gate code works overnight.",
        "detail": "This is the lot people mean when they say Spring Mills. It is the widest mix of sizes, from a closet up to a 20 × 30, and it is the one with a manager on site during office hours.",
        "features": ["On-site manager", "Drive-up doors", "Gate code, day and night", "Cameras", "Fenced", "Pest control"],
        "kind": "door",
        "buildings": [
            ("A", "5x10", 14, 43, 7),
            ("B", "10x10", 14, 66, 4),
            ("C", "10x15", 12, 89, 3),
            ("D", "10x20", 12, 130, 3),
            ("E", "10x25", 8, 136, 3),
            ("F", "12x30", 6, 178, 2),
            ("G", "20x30", 4, 231, 2),
        ],
    },
    {
        "id": "spring-mills-north",
        "name": "Spring Mills North",
        "full": "Spring Mills North",
        "street": "1058 T.J. Jackson Drive",
        "city": "Falling Waters, WV 25419",
        "area": "Northern Berkeley County",
        "countLabel": "435 large units",
        "pinX": 60,
        "pinY": 16,
        "summary": "The larger doors. The lot is lighted, and the gate is electronic day and night.",
        "detail": "North is for people who already know they need a wider unit. Every building here starts at 10 feet across. The lot is fully lighted.",
        "features": ["435 large units", "Drive-up doors", "Electronic gate, day and night", "Fully lighted", "Cameras", "Fenced", "Pest control"],
        "kind": "door",
        "buildings": [
            ("A", "10x10", 12, 66, 4),
            ("B", "10x15", 12, 89, 3),
            ("C", "10x20", 12, 130, 3),
            ("D", "12x20", 10, 136, 3),
            ("E", "12x25", 8, 148, 2),
        ],
    },
    {
        "id": "stonecrest",
        "name": "Stonecrest",
        "full": "Stonecrest Self-Storage",
        "street": "236 Ceritos Trail",
        "city": "Martinsburg, WV 25403",
        "area": "Hedgesville, next to the DMV",
        "countLabel": "Over 325 units",
        "pinX": 18,
        "pinY": 50,
        "summary": "Hedgesville, next to the DMV. Gated, lighted, and on camera.",
        "detail": "Stonecrest sits in Hedgesville, next to the DMV. Handy if you already drive this way. The lot is gated, lighted, and on camera, with drive-up doors.",
        "features": ["Next to the DMV", "Drive-up doors", "Gate code, day and night", "Fully lighted", "Cameras", "Fenced", "Pest control"],
        "kind": "door",
        "buildings": [
            ("A", "10x10", 14, 66, 4),
            ("B", "10x15", 12, 89, 3),
            ("C", "10x20", 10, 130, 3),
            ("D", "20x20", 6, 250, 2),
        ],
    },
    {
        "id": "eagle",
        "name": "Eagle School",
        "full": "Eagle School Road Storage",
        "street": "41 Veronica Drive",
        "city": "Martinsburg, WV 25404",
        "area": "Off Eagle School Road",
        "countLabel": "230 units",
        "pinX": 44,
        "pinY": 70,
        "summary": "Two sizes, on Veronica Drive. Drive up, and use the gate any hour.",
        "detail": "Eagle School Road Storage is on Veronica Drive, off Eagle School Road, with an easy path to Route 11 and I-81. The lot is 10 × 10 and 10 × 20 only, which keeps the choice simple.",
        "features": ["230 units", "Drive-up doors", "Gate code, day and night", "Cameras", "Fenced", "Pest control"],
        "kind": "door",
        "buildings": [
            ("A", "10x10", 16, 66, 4),
            ("B", "10x20", 14, 130, 3),
            ("C", "10x10", 12, 66, 4),
            ("D", "10x20", 10, 130, 3),
        ],
    },
    {
        "id": "rv",
        "name": "RV and boat",
        "full": "RPI RV and boat storage",
        "street": "217 Lynnhaven Drive",
        "city": "Martinsburg, WV 25404",
        "area": "Northern Berkeley County",
        "countLabel": "Over 85 outdoor stalls",
        "pinX": 76,
        "pinY": 40,
        "summary": "Outdoor stalls for an RV, a boat, a trailer, or a camper. Your own keypad code.",
        "detail": "A fenced outdoor lot for RVs, boats, trailers, campers, and four-wheelers. Stalls run from 10 × 40 up to 12 × 60. The lot is lighted and on camera, and you get a keypad code that works day and night.",
        "features": ["Outdoor stalls", "Your own keypad code", "Fully lighted", "Cameras", "Fenced", "Month to month"],
        "kind": "stall",
        "buildings": [
            ("A", "10x40", 12, 75, 2),
            ("B", "11x40", 10, 80, 3),
            ("C", "12x40", 8, 85, 2),
            ("D", "12x60", 6, 90, 2),
        ],
    },
]

FEATURED = {
    ("spring-mills", "B"),
    ("spring-mills-north", "C"),
    ("stonecrest", "B"),
    ("rv", "C"),
}


def status_for(index, every):
    if (index * 5 + 2) % every == 0:
        return "open"
    if index % 17 == 8:
        return "hold"
    return "rented"


def main():
    facilities = []
    openings = []
    featured = []
    offers = {sid: [] for sid in SIZES}

    for fac in FACILITIES:
        buildings = []
        open_count = hold_count = rented_count = 0
        prices = []
        for bid, size_id, count, price, every in fac["buildings"]:
            size = SIZES[size_id]
            units = []
            for i in range(1, count + 1):
                status = status_for(i, every)
                uid = f"{bid}-{i:02d}"
                unit = {"id": uid, "status": status}
                if status == "open" and (fac["id"], bid) in FEATURED and not any(
                    item["facility"] == fac["id"] and item["unit"] == uid for item in featured
                ) and not any(item["facility"] == fac["id"] for item in featured):
                    unit["featured"] = True
                units.append(unit)
                if status == "open":
                    open_count += 1
                    item = {
                        "facility": fac["id"],
                        "facilityName": fac["name"],
                        "street": fac["street"],
                        "city": fac["city"],
                        "unit": uid,
                        "size": size_id,
                        "label": size["label"],
                        "sqft": size["sqft"],
                        "fits": size["fits"],
                        "price": price,
                        "kind": fac["kind"],
                        "w": size["w"],
                        "d": size["d"],
                    }
                    openings.append(item)
                    if unit.get("featured"):
                        featured.append(item)
                elif status == "hold":
                    hold_count += 1
                else:
                    rented_count += 1
            buildings.append({
                "id": bid,
                "name": ("Row " if fac["kind"] == "stall" else "Building ") + bid,
                "size": size_id,
                "label": size["label"],
                "sqft": size["sqft"],
                "fits": size["fits"],
                "w": size["w"],
                "d": size["d"],
                "price": price,
                "units": units,
            })
            prices.append(price)
            offers[size_id].append({"facility": fac["id"], "name": fac["name"], "price": price})

        facilities.append({
            "id": fac["id"],
            "name": fac["name"],
            "full": fac["full"],
            "street": fac["street"],
            "city": fac["city"],
            "area": fac["area"],
            "countLabel": fac["countLabel"],
            "pinX": fac["pinX"],
            "pinY": fac["pinY"],
            "summary": fac["summary"],
            "detail": fac["detail"],
            "features": fac["features"],
            "kind": fac["kind"],
            "fromPrice": min(prices),
            "openCount": open_count,
            "holdCount": hold_count,
            "rentedCount": rented_count,
            "unitCount": open_count + hold_count + rented_count,
            "buildings": buildings,
        })

    size_guide = []
    for sid, size in SIZES.items():
        if not offers[sid]:
            continue
        size_guide.append({
            "id": sid,
            **size,
            "fromPrice": min(o["price"] for o in offers[sid]),
            "offers": offers[sid],
        })

    payload = {
        "sizes": SIZES,
        "facilities": facilities,
        "openings": openings,
        "featured": featured,
        "sizeGuide": size_guide,
        "totals": {
            "open": len(openings),
            "facilities": len(facilities),
        },
    }
    out = ROOT / "data" / "inventory.json"
    out.write_text(json.dumps(payload, indent=2) + "\n")
    print(f"wrote {out}")
    for fac in facilities:
        print(f"  {fac['id']}: {fac['openCount']} open, {fac['holdCount']} hold, {fac['rentedCount']} rented, from ${fac['fromPrice']}")
    print("featured", [(f["facility"], f["unit"], f["label"], f["price"]) for f in featured])
    print("openings", len(openings))


if __name__ == "__main__":
    main()
