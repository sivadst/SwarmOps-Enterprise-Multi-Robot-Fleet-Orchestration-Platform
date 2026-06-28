import json
import random
import os
from pydantic import BaseModel
from typing import List, Tuple

class Point(BaseModel):
    x: float
    y: float

class WarehouseZone(BaseModel):
    id: str
    type: str  # rack, picking, packing, dock, charging, maintenance, wall, safety
    bounds: List[Point] # Assuming rectangular, storing top-left, bottom-right or 4 corners

class WarehouseLayout(BaseModel):
    width: float
    height: float
    zones: List[WarehouseZone]
    
def generate_deterministic_warehouse(seed: int = 42, width: float = 200.0, height: float = 200.0) -> WarehouseLayout:
    random.seed(seed)
    
    zones = []
    
    # Outer walls
    zones.append(WarehouseZone(
        id="wall_north", type="wall",
        bounds=[Point(x=0, y=0), Point(x=width, y=1)]
    ))
    zones.append(WarehouseZone(
        id="wall_south", type="wall",
        bounds=[Point(x=0, y=height-1), Point(x=width, y=height)]
    ))
    zones.append(WarehouseZone(
        id="wall_east", type="wall",
        bounds=[Point(x=width-1, y=0), Point(x=width, y=height)]
    ))
    zones.append(WarehouseZone(
        id="wall_west", type="wall",
        bounds=[Point(x=0, y=0), Point(x=1, y=height)]
    ))
    
    # Racks (Central area)
    for row in range(10):
        for col in range(20):
            x_start = 20 + col * 8
            y_start = 20 + row * 15
            if x_start + 6 < width - 20 and y_start + 10 < height - 20:
                zones.append(WarehouseZone(
                    id=f"rack_{row}_{col}", type="rack",
                    bounds=[Point(x=x_start, y=y_start), Point(x=x_start+6, y=y_start+10)]
                ))
    
    # Picking & Packing (East side)
    for i in range(5):
        y_start = 30 + i * 20
        zones.append(WarehouseZone(
            id=f"picking_{i}", type="picking",
            bounds=[Point(x=width-30, y=y_start), Point(x=width-10, y=y_start+8)]
        ))
        zones.append(WarehouseZone(
            id=f"packing_{i}", type="packing",
            bounds=[Point(x=width-30, y=y_start+10), Point(x=width-10, y=y_start+18)]
        ))

    # Docks (South side)
    for i in range(5):
        x_start = 30 + i * 30
        zones.append(WarehouseZone(
            id=f"dock_{i}", type="dock",
            bounds=[Point(x=x_start, y=height-15), Point(x=x_start+20, y=height-2)]
        ))

    # Charging Stations (West side)
    for i in range(10):
        y_start = 20 + i * 15
        zones.append(WarehouseZone(
            id=f"charging_{i}", type="charging",
            bounds=[Point(x=2, y=y_start), Point(x=8, y=y_start+10)]
        ))

    # Maintenance (North West)
    zones.append(WarehouseZone(
        id="maintenance_main", type="maintenance",
        bounds=[Point(x=2, y=2), Point(x=30, y=18)]
    ))
    
    return WarehouseLayout(width=width, height=height, zones=zones)

def get_or_create_warehouse(filepath: str = "shared/warehouse_layout.json") -> WarehouseLayout:
    if os.path.exists(filepath):
        with open(filepath, "r") as f:
            data = json.load(f)
            return WarehouseLayout(**data)
    else:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        layout = generate_deterministic_warehouse()
        with open(filepath, "w") as f:
            f.write(layout.model_dump_json(indent=2))
        return layout

if __name__ == "__main__":
    layout = get_or_create_warehouse()
    print(f"Warehouse generated with {len(layout.zones)} zones.")
