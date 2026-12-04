-- Données de démo. Photos : Wikimedia Commons, licences libres.

INSERT INTO nichoirs (name, location) VALUES
('Nichoir 1', 'Cour de récréation'),
('Nichoir 2', 'Jardin'),
('Nichoir 3', 'Préau'),
('Nichoir 4', 'Potager'),
('Nichoir 5', 'Entrée de l''école');

INSERT INTO photos (nichoir_id, species, image_url, taken_at) VALUES
(1, 'Mésange charbonnière',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Parus_major_Luc_Viatour.jpg?width=800',
 datetime('now', '-6 days')),
(1, 'Mésange charbonnière',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Great_tit_side-on.jpg?width=800',
 datetime('now', '-5 days')),
(1, 'Mésange charbonnière (oisillons)',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Parus.JPG?width=800',
 datetime('now', '-4 days')),
(2, 'Mésange bleue',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Eurasian_blue_tit_Lancashire.jpg?width=800',
 datetime('now', '-3 days')),
(2, 'Rouge-gorge familier',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Erithacus_rubecula_with_cocked_head.jpg?width=800',
 datetime('now', '-2 days')),
(3, 'Sittelle torchepot',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Sitta_europaea_wildlife_2_1.jpg?width=800',
 datetime('now', '-1 day')),
(3, 'Sittelle torchepot (au nichoir)',
 'https://commons.wikimedia.org/wiki/Special:FilePath/Sitta_europaea_-England_-nest_box-8.jpg?width=800',
 datetime('now', '-2 hours'));
