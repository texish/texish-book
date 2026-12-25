# How many moons are larger than our own?
BEGIN { ours = 3475 }
$2 > ours { count++; print $1 }
END { print count " of " NR }
