CREATE_TEST = '''CREATE TABLE IF NOT EXISTS test  (
	id INTEGER PRIMARY KEY, 
 	name TEXT,
  	image TEXT
)'''

CREATE_VOPROSI = '''CREATE TABLE IF NOT EXISTS voprosi  (
	id INTEGER PRIMARY KEY,
  	correct TEXT,
	incorrect TEXT,
  	text TEXT
)'''

CREATE_CONTENT = '''CREATE TABLE IF NOT EXISTS content  (
	id INTEGER PRIMARY KEY,
	test_id INTEGER,
  	vopros_id INTEGER,
  	FOREIGN KEY (test_id) REFERENCES test (id),
	FOREIGN KEY (vopros_id) REFERENCES voprosi (id)
)'''
DROP = 'DROP TABLE IF EXISTS '

INSERT_CONTENT = 'INSERT INTO content(test_id,vopros_id) VALUES (?,?)'

INSERT_TEST = 'INSERT INTO test(name,image) VALUES (?,?)'

INSERT_VOPROSI = 'INSERT INTO voprosi(text,correct,incorrect) VALUES (?,?,?)'

NEXT_QUESTION_ID = """SELECT content.id, 
    voprosi.text, voprosi.correct, voprosi.incorrect
    FROM voprosi, content
    WHERE content.vopros_id = voprosi.id
    AND content.id > ? AND content.test_id = ?
    ORDER BY content.id"""

CHECK_RIGHTS = """SELECT content.id, voprosi.text, voprosi.correct
    FROM voprosi, content
    WHERE content.id = ? AND (voprosi.correct LIKE ?)"""

GET_FIRST = """SELECT vopros_id
    FROM content
    WHERE test_id = ?
    ORDER BY vopros_id
    LIMIT 1"""

SELECT = 'SELECT * FROM '
PRAGMA = "PRAGMA foreign_keys=on"

TESTS = [
    ('Страны', 'map.webp'),
    ('Население', 'map.webp')
]
VOPROSI = [
    ('В какой стране самое большое население?', 'Индия', 'Китай|США|Россия'),
    ('Самая большая страна в мире?', 'Россия','США|Китай|Канада'),
    ('В какой стране базируется компания Valve?', 'США', 'Россия|Канада|Нидерланды'),
    ('В какой стране находиться самая высокая гора в мире?', 'Непал', 'Китай|Камбоджа|Казахстан'),
    ('В какой стране самая большая плотность населения на км^2?','Монако','Индия|Германия|Япония'),
    ('Какая страна занимает по площади весь материк?','Австралия','Россия|Бразилия|Япония')
]
CONTENT = [
    (1,1),
    (1,2),
    (1,3),
    (1,4),
    (1,5),
    (1,6),
    (2,1),
	(2,2),
	(2,3),
	(2,4),
	(2,5),
	(2,6),
]
