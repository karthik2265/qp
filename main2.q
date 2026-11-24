\l dbmaint.q
\l weatherdb
// show 5 sublist select from weather;
addcol[`:.;`weather;`temperatureC;0n];
renamecol[`:.;`weather;`sensorId;`sensorTemp];
\l .
// show 5 sublist select from weather;


// 1 - first sensorTemp (earliest time)
show 1 sublist select from `time xasc select from weather where date=2026.01.25;

// 2 - last sensorTemp (latest time)
show 1 sublist select from `time xdesc select from weather where date=2026.01.25;
