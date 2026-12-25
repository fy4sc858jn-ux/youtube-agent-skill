# Zeitplan: Bilder je Runde (24 fps), Reihenfolge Zwerg, Eis, Ente, Diamant
FPS=24; START={2:0,1:116,3:216,4:336}; LANG={1:100,2:116,3:120,4:236}; ENDE=572; KNALL=336+121-1
T=lambda n,f:(START[n]+f-1)/FPS
# Tonnen-Anzeige: (Runde, [(bild, tonnen)])
TON={2:[(1,0),(38,0),(52,.8),(66,1.2),(80,0)],1:[(1,0),(36,0),(44,3.5),(56,4),(70,0)],3:[(1,0),(34,0),(54,9),(68,9),(74,0)],4:[(1,0),(42,0),(60,20),(90,55),(120,100),(236,100)]}
