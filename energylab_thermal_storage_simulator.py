def simulate(days=2):
    mass=300; cp=4.186; temp=32; backup=0; rows=[]
    for hour in range(days*24):
        h=hour%24
        solar=max(0,3.2*(1-abs(h-13)/6)) if 7<=h<=18 else 0      # kW from collector
        draw=18 if h in (7,8,20) else 4 if h in (12,19) else 0    # litres/hour
        loss=0.004*(temp-28)                                       # kW standing loss
        temp+= (solar-loss)*3600/(mass*cp)
        temp-= draw*(temp-24)/mass                                 # cold refill mixing
        if temp<42 and h in (7,20):
            need=(42-temp)*mass*cp/3600; backup+=need; temp=42
        rows.append((hour,temp,solar))
    return rows,backup
def main():
    rows,backup=simulate()
    for hour,temp,solar in rows[::4]:
        print(f"day {hour//24+1} {hour%24:02d}:00 tank {temp:.1f} C  solar input {solar:.2f} kW")
    print(f"Backup heater energy over 2 days: {backup:.2f} kWh | final tank {rows[-1][1]:.1f} C")
if __name__=="__main__": main()
