"""Tropical cyclone classifier."""
def saffir_simpson(wind_kmh):
    if wind_kmh<63: return "Tropical Depression"
    if wind_kmh<119: return "Tropical Storm"
    if wind_kmh<154: return "Category 1"
    if wind_kmh<178: return "Category 2"
    if wind_kmh<209: return "Category 3 (Major)"
    if wind_kmh<252: return "Category 4 (Major)"
    return "Category 5 (Major)"

def imd_scale(wind_kmh):
    if wind_kmh<31: return "Low Pressure Area"
    if wind_kmh<50: return "Depression"
    if wind_kmh<62: return "Deep Depression"
    if wind_kmh<89: return "Cyclonic Storm"
    if wind_kmh<118: return "Severe Cyclonic Storm"
    if wind_kmh<167: return "Very Severe Cyclonic Storm"
    if wind_kmh<222: return "Extremely Severe Cyclonic Storm"
    return "Super Cyclonic Storm"

def surge_estimate_m(wind_kmh):
    # rough empirical scaling, capped
    return round(min(7.5, max(0,(wind_kmh-60)/35)),1)

if __name__=="__main__":
    for w in [45,85,130,185,230,280]:
        print(f"{w} km/h ({w/1.852:.0f} kt): {saffir_simpson(w)} | IMD: {imd_scale(w)} | Surge ~{surge_estimate_m(w)}m")
