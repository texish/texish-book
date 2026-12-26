sqlite3 -box moons.db \
  "SELECT name, km FROM moons WHERE km > 5000"
