/*****PLEASE ENTER YOUR DETAILS BELOW*****/
--T2-rm-insert.sql

--Student ID: 35103108
--Student Name: Foo Yun Yin

/* Comments for your marker:
I acknowledge the use of artificial intelligence in generating certain names and personal details for this assignment.
https://chatgpt.com/share/684c1539-a508-800d-b36a-d48cc246577b


*/

-- Task 2 Load the COMPETITOR, ENTRY and TEAM tables with your own
-- test data following the data requirements expressed in the brief

-- =======================================
-- COMPETITOR
-- =======================================
INSERT INTO competitor VALUES (
    1,
    'Alex', 
    'Langley', 
    'M',
    TO_DATE('08/FEB/2009', 'DD/MON/YYYY'),
    'alexl@gmail.com',
    'N',
    '0421085729'
);

INSERT INTO competitor VALUES (
    2,
    'Sophia', 
    'Nguyen', 
    'F',
    TO_DATE('22/NOV/2004', 'DD/MON/YYYY'),
    'sophianguyen@gmail.com',
    'N',
    '0419476810'
);

INSERT INTO competitor VALUES (
    3,
    'Liam', 
    'Patel', 
    'M',
    TO_DATE('29/MAR/2003', 'DD/MON/YYYY'),
    'liampatel@gmail.com',
    'N',
    '0428951937'
);

INSERT INTO competitor VALUES (
    4,
    'Josefina', 
    'Retondo', 
    'F',
    TO_DATE('26/MAR/2004', 'DD/MON/YYYY'),
    'joseretondo@gmail.com',
    'Y',
    '0489302056'
);

INSERT INTO competitor VALUES (
    5,
    'Nathaniel', 
    'Brooks', 
    'M',
    TO_DATE('10/JAN/2005', 'DD/MON/YYYY'),
    'nathanielbrooks@gmail.com',
    'Y',
    '0477581826'
);

INSERT INTO competitor VALUES (
    6,
    'Isabelle', 
    'Lim', 
    'F',
    TO_DATE('19/AUG/2003', 'DD/MON/YYYY'),
    'isabellelim@gmail.com',
    'Y',
    '0411538462'
);

INSERT INTO competitor VALUES (
    7,
    'Marcus', 
    'Lee', 
    'M',
    TO_DATE('31/OCT/1999', 'DD/MON/YYYY'),
    'marcuslim@gmail.com',
    'N',
    '0482481082'
);

INSERT INTO competitor VALUES (
    8,
    'Karen', 
    'Walters', 
    'F',
    TO_DATE('14/MAY/1973', 'DD/MON/YYYY'),
    'karenwalters@gmail.com',
    'Y',
    '0488164917'
);

INSERT INTO competitor VALUES (
    9,
    'Alan', 
    'Cho', 
    'M',
    TO_DATE('03/APR/1961', 'DD/MON/YYYY'),
    'alancho@gmail.com',
    'N',
    '0466284018'
);

INSERT INTO competitor VALUES (
    10,
    'Grace', 
    'Connor', 
    'F',
    TO_DATE('26/AUG/1984', 'DD/MON/YYYY'),
    'graceconnor@gmail.com',
    'Y',
    '0472831692'
);

INSERT INTO competitor VALUES (
    11,
    'Thomas', 
    'Iqbal', 
    'M',
    TO_DATE('17/FEB/1978', 'DD/MON/YYYY'),
    'thomasiqbal@gmail.com',
    'N',
    '0472941762'
);

INSERT INTO competitor VALUES (
    12,
    'Mei', 
    'Ling', 
    'F',
    TO_DATE('08/JUL/1959', 'DD/MON/YYYY'),
    'meiling@gmail.com',
    'Y',
    '0448527492'
);

INSERT INTO competitor VALUES (
    13,
    'Peter', 
    'Reynolds', 
    'M',
    TO_DATE('01/SEP/1980', 'DD/MON/YYYY'),
    'peterreynolds@gmail.com',
    'N',
    '0427194916'
);

INSERT INTO competitor VALUES (
    14,
    'Helena', 
    'Foster', 
    'F',
    TO_DATE('25/DEC/1968', 'DD/MON/YYYY'),
    'helenafoster@gmail.com',
    'N',
    '0488273195'
);

INSERT INTO competitor VALUES (
    15,
    'Yun', 
    'Yin', 
    'F',
    TO_DATE('05/SEP/2004', 'DD/MON/YYYY'),
    'yunyin@gmail.com',
    'Y',
    '0422321582'
);
-- =======================================
-- ENTRY
-- =======================================
----------- event 1
INSERT INTO entry VALUES (
    1, --(5k, 22sep 2024)
    1, --(num 1 for 22sep2024 carn)
    TO_DATE('09:30:29', 'hh24:mi:ss'),
    TO_DATE('10:06:27', 'hh24:mi:ss'),
    TO_DATE('00:35:38', 'hh24:mi:ss'),
    14,
    Null,
    2
);
-- competitor 14, entering event 1 with entry 1 at carn 1, with team 1

INSERT INTO entry VALUES (
    1, --(5k, 22sep 2024)
    2, 
    TO_DATE('09:33:48', 'hh24:mi:ss'),
    TO_DATE('10:24:35', 'hh24:mi:ss'),
    TO_DATE('00:50:47', 'hh24:mi:ss'),
    13,
    Null, 
    1
);

INSERT INTO entry VALUES (
    1, --(5k, 22sep 2024)
    3,
    TO_DATE('09:30:02', 'hh24:mi:ss'),
    TO_DATE('10:03:35', 'hh24:mi:ss'),
    TO_DATE('00:33:33', 'hh24:mi:ss'),
    4,
    Null, 
    4
);

----------event 2
INSERT INTO entry VALUES (
    2, --(10k, 22sep 2024)
    1, --(num 1 for 22sep2024 carn)
    TO_DATE('08:40:30', 'hh24:mi:ss'),
    NULL,
    NULL,
    8,
    Null, 
    3
);

INSERT INTO entry VALUES (
    2, --(10k, 22sep 2024)
    2, --(num 1 for 22sep2024 carn)
    TO_DATE('08:40:30', 'hh24:mi:ss'),
    TO_DATE('09:50:35', 'hh24:mi:ss'),
    TO_DATE('01:10:05', 'hh24:mi:ss'),
    10,
    Null, 
    2
);

------------------------event 3--------------
INSERT INTO entry VALUES (
    3, 
    1, 
    TO_DATE('09:03:26', 'hh24:mi:ss'),
    TO_DATE('09:48:46', 'hh24:mi:ss'),
    TO_DATE('00:45:20', 'hh24:mi:ss'),
    1,
    Null, 
    2
);

INSERT INTO entry VALUES (
    3, 
    2, 
    TO_DATE('09:10:56', 'hh24:mi:ss'),
    TO_DATE('09:32:46', 'hh24:mi:ss'),
    TO_DATE('00:21:50', 'hh24:mi:ss'),
    14,
    Null, 
    2
);

INSERT INTO entry VALUES (
    3, 
    3, 
    TO_DATE('09:10:59', 'hh24:mi:ss'),
    NULL,
    NULL,
    4,
    Null, 
    3
);

-------------------EVENT 4-----------------------
INSERT INTO entry VALUES (
    4, 
    1, 
    TO_DATE('08:40:50', 'hh24:mi:ss'),
    TO_DATE('09:56:23', 'hh24:mi:ss'),
    TO_DATE('01:15:33', 'hh24:mi:ss'),
    7,
    NULL, 
    3
);

INSERT INTO entry VALUES (
    4, 
    2, 
    TO_DATE('08:38:11', 'hh24:mi:ss'),
    TO_DATE('09:56:23', 'hh24:mi:ss'),
    TO_DATE('01:15:33', 'hh24:mi:ss'),
    8,
    Null, 
    NULL
);

------------------ EVENT 5

INSERT INTO entry VALUES (
    5, 
    1, 
    TO_DATE('08:20:50', 'hh24:mi:ss'),
    TO_DATE('09:33:23', 'hh24:mi:ss'),
    TO_DATE('01:12:33', 'hh24:mi:ss'),
    9,
    Null, 
    NULL
);

---------------EVENT 6

INSERT INTO entry VALUES (
    6,
    1,
    TO_DATE('08:40:23', 'hh24:mi:ss'),
    TO_DATE('09:00:23', 'hh24:mi:ss'),
    TO_DATE('00:20:00', 'hh24:mi:ss'),
    9,
    Null, 
    NULL
);

INSERT INTO entry VALUES (
    6,
    2,
    TO_DATE('08:30:23', 'hh24:mi:ss'),
    TO_DATE('09:00:23', 'hh24:mi:ss'),
    TO_DATE('00:30:00', 'hh24:mi:ss'),
    3,
    NULL,
    NULL
);

----------------------EVENT 7
INSERT INTO entry VALUES (
    7,
    1,
    TO_DATE('08:39:23', 'hh24:mi:ss'),
    TO_DATE('09:40:56', 'hh24:mi:ss'),
    TO_DATE('01:01:33', 'hh24:mi:ss'),
    2,
    Null, 
    NULL
);

INSERT INTO entry VALUES (
    7,
    2,
    TO_DATE('08:42:23', 'hh24:mi:ss'),
    TO_DATE('09:40:56', 'hh24:mi:ss'),
    TO_DATE('00:58:33', 'hh24:mi:ss'),
    7,
    NULL, 
    NULL
);

-------------------------EVENT 8
INSERT INTO entry VALUES (
    8,
    1,
    TO_DATE('08:42:23', 'hh24:mi:ss'),
    TO_DATE('09:40:56', 'hh24:mi:ss'),
    TO_DATE('00:58:33', 'hh24:mi:ss'),
    11,
    Null, 
    NULL
);

INSERT INTO entry VALUES (
    8,
    2,
    TO_DATE('08:35:23', 'hh24:mi:ss'),
    TO_DATE('09:20:56', 'hh24:mi:ss'),
    TO_DATE('00:45:33', 'hh24:mi:ss'),
    14,
    NULL, 
    NULL
);

-------------EVENT 9
INSERT INTO entry VALUES (
    9,
    1,
    TO_DATE('08:03:44', 'hh24:mi:ss'),
    TO_DATE('09:40:53', 'hh24:mi:ss'),
    TO_DATE('01:37:09', 'hh24:mi:ss'),
    4,
    NULL, 
    NULL
);

INSERT INTO entry VALUES (
    9,
    2,
    TO_DATE('08:09:44', 'hh24:mi:ss'),
    TO_DATE('09:30:53', 'hh24:mi:ss'),
    TO_DATE('01:29:09', 'hh24:mi:ss'),
    8,
    NULL, 
    NULL
);

--------------------------EVENT 10

INSERT INTO entry VALUES (
    10,
    1,
    TO_DATE('08:09:44', 'hh24:mi:ss'),
    TO_DATE('08:43:53', 'hh24:mi:ss'),
    TO_DATE('00:34:09', 'hh24:mi:ss'),
    9,
    NULL, 
    NULL
);

INSERT INTO entry VALUES (
    10,
    2,
    TO_DATE('08:13:44', 'hh24:mi:ss'),
    TO_DATE('08:59:53', 'hh24:mi:ss'),
    TO_DATE('00:34:09', 'hh24:mi:ss'),
    7,
    NULL, 
    NULL
);

----------------- EVENT 11
INSERT INTO entry VALUES (
    11,
    1,
    TO_DATE('07:46:15', 'hh24:mi:ss'),
    TO_DATE('10:12:18', 'hh24:mi:ss'),
    TO_DATE('02:26:03', 'hh24:mi:ss'),
    6,
    NULL, 
    NULL
);

INSERT INTO entry VALUES (
    11,
    2,
    TO_DATE('07:48:10', 'hh24:mi:ss'),
    TO_DATE('13:07:42', 'hh24:mi:ss'),
    TO_DATE('05:19:32', 'hh24:mi:ss'),
    10,
    NULL, 
    NULL
);

-------------EVENT 12
INSERT INTO entry VALUES (
    12,
    1,
    NULL,
    NULL,
    NULL, 
    1,
    NULL, 
    4
);

INSERT INTO entry VALUES (
    12,
    2,
    NULL,
    NULL,
    NULL,
    2,
    NULL, 
    3
);

----------------EVENT 13
INSERT INTO entry VALUES (
    13,
    1,
    NULL,
    NULL,
    NULL,
    11,
    NULL, 
    3
);

INSERT INTO entry VALUES (
    13,
    2,
    NULL,
    NULL,
    NULL,
    12,
    NULL, 
    1
);

-------------------------EVENT 14
INSERT INTO entry VALUES (
    14,
    1,
    NULL,
    NULL,
    NULL,
    6,
    NULL, 
    NULL
);

INSERT INTO entry VALUES (
    14,
    2,
    NULL,
    NULL,
    NULL,
    15,
    NULL, 
    NULL
);

INSERT INTO entry VALUES (
    14,
    3,
    NULL,
    NULL,
    NULL,
    7, 
    NULL, 
    2
);
-- =======================================
-- TEAM
-- =======================================
INSERT INTO team VALUES (
    1, 
    'Wildcats',
    TO_DATE('22/SEP/2024', 'DD/MON/YYYY'),
    1,
    1
);

INSERT INTO team VALUES (
    2, 
    'Gogoboi',
    TO_DATE('22/SEP/2024', 'DD/MON/YYYY'),
    2,
    1
);

INSERT INTO team VALUES (
    3, 
    'Pikipoo',
    TO_DATE('05/OCT/2024', 'DD/MON/YYYY'),
    3,
    1
);

INSERT INTO team VALUES (
    4, 
    'Wildcats',
    TO_DATE('05/OCT/2024', 'DD/MON/YYYY'),
    3,
    2
);

INSERT INTO team VALUES (
    5, 
    'Childe',
    TO_DATE('02/FEB/2025', 'DD/MON/YYYY'),
    6,
    1
);

-- inserting team members

update entry SET team_id = 1
Where (event_id, entry_no) IN (
    (1, 1),
    (1, 2),
    (1, 3)
);

update entry SET team_id = 2
Where (event_id, entry_no) IN (
    (2, 1),
    (2, 2)
);

update entry SET team_id = 3
Where (event_id, entry_no) IN (
    (3, 1),
    (5, 1),
    (4, 2)
);

update entry SET team_id = 4
Where (event_id, entry_no) IN (
    (3, 2),
    (3, 3),
    (4, 1)
);

update entry SET team_id = 5
Where (event_id, entry_no) IN (
    (6, 1),
    (6, 2),
    (7, 1),
    (7, 2)
);

COMMIT;