CREATE TABLE moons (name TEXT, planet TEXT, km INT, days REAL);

INSERT INTO moons VALUES
  ('Io',       'Jupiter', 3643,  1.769),
  ('Europa',   'Jupiter', 3122,  3.551),
  ('Ganymede', 'Jupiter', 5268,  7.155),
  ('Callisto', 'Jupiter', 4821, 16.689),
  ('Titan',    'Saturn',  5149, 15.945);

-- tag::near[]
SELECT name, planet, km, days
FROM moons
WHERE planet = 'Jupiter' AND days < 10
ORDER BY days;
-- end::near[]
