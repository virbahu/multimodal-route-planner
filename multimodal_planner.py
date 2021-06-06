import numpy as np
from heapq import heappush, heappop
MODES={"truck":{"speed_kmh":60,"cost_per_tkm":0.08,"co2_per_tkm":0.062,"min_vol":0},
       "rail":{"speed_kmh":40,"cost_per_tkm":0.03,"co2_per_tkm":0.022,"min_vol":20},
       "ocean":{"speed_kmh":30,"cost_per_tkm":0.01,"co2_per_tkm":0.008,"min_vol":100},
       "air":{"speed_kmh":800,"cost_per_tkm":0.45,"co2_per_tkm":0.602,"min_vol":0}}
def find_routes(legs, weight_t, priority="cost"):
    total_cost=0; total_time=0; total_co2=0; plan=[]
    for leg in legs:
        best=None; best_val=float('inf')
        for mode,spec in MODES.items():
            if mode not in leg["modes"]: continue
            cost=weight_t*leg["distance_km"]*spec["cost_per_tkm"]
            time_hr=leg["distance_km"]/spec["speed_kmh"]+leg.get("transfer_hr",0)
            co2=weight_t*leg["distance_km"]*spec["co2_per_tkm"]
            val=cost if priority=="cost" else time_hr if priority=="time" else co2
            if val<best_val: best_val=val; best={"leg":leg["name"],"mode":mode,"cost":round(cost,0),"hours":round(time_hr,1),"co2_kg":round(co2,1)}
        if best: plan.append(best); total_cost+=best["cost"]; total_time+=best["hours"]; total_co2+=best["co2_kg"]
    return {"plan":plan,"total_cost":round(total_cost,0),"total_hours":round(total_time,1),"total_co2_kg":round(total_co2,1)}
if __name__=="__main__":
    legs=[{"name":"Factory→Port","distance_km":200,"modes":["truck","rail"],"transfer_hr":4},
          {"name":"Port→Port","distance_km":12000,"modes":["ocean"],"transfer_hr":24},
          {"name":"Port→DC","distance_km":300,"modes":["truck","rail"],"transfer_hr":6}]
    print(find_routes(legs,25,"cost"))
