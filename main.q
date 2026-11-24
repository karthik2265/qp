// New q session – load parquet module and read weather data in:

([pq]):use`kx.pq;
weather: pq `$"weather.parquet";
// Convert Fahrenheit to Celsius and add as a new column:

weather:update temperatureC: (temperatureF - 32) * 5 % 9 from select from weather
// Write down the data using .Q.dpft:

days:distinct exec time.date from weather;
path:hsym `$"data";
fullWeather:weather;
saveDB:{[tab;day] weather::select from tab where time.date in day; .Q.dpft[path;day;`sensorId;`weather] };
saveDB [fullWeather;] each days;
// Load the dbmaint file to rename columns:

\l dbmaint.q
renamecol[path;`weather;`sensorId;`sensorTemp]
// Reload database to check:

\l data
// Quiz answers
// For partition 2026.01.25, what is the first sensorTemp in the table?

select first sensorTemp from weather where date=2026.01.25
// 0
// For partition 2026.01.25, what is the last sensorTemp in the table?

select last sensorTemp from weather where date=2026.01.25
// 99