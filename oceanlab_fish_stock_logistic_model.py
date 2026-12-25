def simulate(n0,r,k,harvest_rate,years):
    n,rows=n0,[]
    for y in range(years+1):
        catch=harvest_rate*n; rows.append((y,n,catch))
        n=max(0.0,n+r*n*(1-n/k)-catch)
    return rows
if __name__=="__main__":
    r,k=0.35,100_000
    print(f"MSY = rK/4 = {r*k/4:,.0f} t/yr at stock K/2 = {k/2:,.0f} t, harvest rate r/2={r/2:.3f}")
    for rate in (0.05,0.12,0.175,0.25,0.40):
        rows=simulate(80_000,r,k,rate,30)
        print(f"rate {rate:.3f}: stock yr10={rows[10][1]:,.0f} yr30={rows[30][1]:,.0f} catch yr30={rows[30][2]:,.0f} t")
    print("Year-by-year at optimal rate:")
    for y,n,c in simulate(30_000,r,k,r/2,10): print(f"  yr{y} stock {n:,.0f} t catch {c:,.0f} t")
