x: "earth";
y: "empty";
c: x = y;
idxes: where c=0;
getCuts: {[res;idx]
  if[0=count res; res ,: enlist enlist idx; :res];
  l: last res;
  if[0=count l; l ,: idx; res[(count res)-1]:l; :res];
  pi: last l;
  if[1=idx-pi; l ,: idx; res[(count res)-1]:l; :res];
  res ,: enlist enlist idx;
  res
  }
cuts: (enlist ()) getCuts/ idxes;
ans: {[c] (x[c];y[c])} each cuts;
show ans;
