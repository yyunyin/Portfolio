--****PLEASE ENTER YOUR DETAILS BELOW****
--T3-rm-dm.sql

--Student ID: 35103108
--Student Name: Foo Yun Yin

/* Comments for your marker:




*/

--(a)
-- dropping sequence
DROP SEQUENCE seq_competitor_id;
DROP SEQUENCE seq_team_id;

-- creating sequence
CREATE SEQUENCE seq_competitor_id START WITH 100 INCREMENT BY 5;
CREATE SEQUENCE seq_team_id START WITH 100 INCREMENT BY 5;


--(b)

--inserting Keith Rose as a competitor
INSERT into COMPETITOR VALUES (
  SEQ_COMPETITOR_ID.nextval,
  'Keith',
  'Rose',
  'M',
  TO_DATE('02/JUN/2003', 'DD/MON/YYYY'),
  'keithrose@gmail.com',
  'Y',
  '0422141112'
);

--Inserting Jackson Bull as a competitor
INSERT into COMPETITOR VALUES (
  SEQ_COMPETITOR_ID.nextval,
  'Jackson',
  'Bull',
  'M',
  TO_DATE('15/FEB/2001', 'DD/MON/YYYY'),
  'jacksonbull@gmail.com',
  'Y',
  '0422412524'
);

--select * from competitor;

--Adding Keith Rose into entry table

INSERT into ENTRY VALUES (
  (SELECT e.event_id 
   from EVENT e 
   join EVENTTYPE et on e.EVENTTYPE_CODE = et.EVENTTYPE_CODE 
   JOIN CARNIVAL c on c.CARN_DATE = e.CARN_DATE
   WHERE UPPER(et.EVENTTYPE_DESC) = UPPER('10 KM RUN')
   AND UPPER(c.CARN_NAME) = upper('RM WINTER SERIES CAULFIELD 2025')  ),

   (SELECT nvl(max(ent.entry_no),0)+1
    FROM ENTRY ent 
    WHERE ent.event_id = (SELECT ev.event_id from event ev 
                          JOIN eventtype evt on evt.eventtype_code = ev.eventtype_code
                          JOIN CARNIVAL c on c.carn_date = ev.carn_date 
                          WHERE UPPER(evt.EVENTTYPE_DESC) = UPPER('10 KM RUN')
                          AND UPPER(c.CARN_NAME) = UPPER('RM WINTER SERIES CAULFIELD 2025'))
    ),

    NULL,
    NULL,
    NULL,

    (SELECT comp_no
    FROM COMPETITOR
    WHERE upper(comp_phone) = upper('0422141112')), -- as only comp phone is unique, first and last name is not confirmed to be

    NULL,

    (SELECT CHAR_ID
    FROM CHARITY 
    WHERE UPPER(char_name) = UPPER('Salvation Army'))
);

--Adding Jackson Bull into entry table
INSERT into ENTRY VALUES (
  (SELECT e.event_id 
   from EVENT e 
   join EVENTTYPE et on e.EVENTTYPE_CODE = et.EVENTTYPE_CODE 
   JOIN CARNIVAL c on c.CARN_DATE = e.CARN_DATE
   WHERE UPPER(et.EVENTTYPE_DESC) = UPPER('10 KM RUN')
   AND UPPER(c.CARN_NAME) = upper('RM WINTER SERIES CAULFIELD 2025')  ),

   (SELECT nvl(max(ent.entry_no),0)+1
    FROM ENTRY ent 
    WHERE ent.event_id = (SELECT ev.event_id from event ev 
                          JOIN eventtype evt on evt.eventtype_code = ev.eventtype_code
                          JOIN CARNIVAL c on c.carn_date = ev.carn_date 
                          WHERE UPPER(evt.EVENTTYPE_DESC) = UPPER('10 KM RUN')
                          AND UPPER(c.CARN_NAME) = UPPER('RM WINTER SERIES CAULFIELD 2025'))
    ),

    NULL,
    NULL,
    NULL,

    (SELECT comp_no
    FROM COMPETITOR
    WHERE upper(comp_phone) = upper('0422412524')), -- as only comp phone is unique, first and last name is not confirmed to be

    NULL,

    (SELECT CHAR_ID
    FROM CHARITY 
    WHERE UPPER(char_name) = UPPER('RSPCA'))
);

--select * from ENTRY;

--creating team
INSERT into TEAM VALUES (
  SEQ_TEAM_ID.nextval,
  'Super Runners',

   (SELECT CARN_DATE 
   FROM CARNIVAL
   WHERE UPPER(carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')),

   (SELECT e.event_id
   FROM event e 
   JOIN carnival c on c.carn_date = e.carn_date
   JOIN eventtype et on et.eventtype_code = e.eventtype_code
   WHERE UPPER(c.carn_name ) = UPPER('RM WINTER SERIES CAULFIELD 2025')
   AND UPPER(et.eventtype_desc) = UPPER('10 KM RUN')),

   (SELECT ent.entry_no
   from entry ent
   JOIN competitor c on c.comp_no = ent.comp_no
   WHERE upper(c.COMP_PHONE) =  UPPER('0422141112')
   AND ent.EVENT_ID = (SELECT ev.event_id from event ev 
                       JOIN eventtype evt on evt.eventtype_code = ev.eventtype_code
                       JOIN CARNIVAL ca on ca.carn_date = ev.carn_date 
                       WHERE UPPER(evt.EVENTTYPE_DESC) = UPPER('10 KM RUN')
                       AND UPPER(ca.CARN_NAME) = UPPER('RM WINTER SERIES CAULFIELD 2025')))
);

--inserting members into team
UPDATE entry SET team_id = (SELECT team_id
                           FROM team
                           WHERE UPPER(team_name) = UPPER('Super Runners')
                           AND carn_date = (SELECT carn_date FROM carnival WHERE UPPER(carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025'))
                           )

 WHERE (event_id, entry_no) IN (
   (  -- Keith Rose
      (SELECT e.event_id
       FROM event e
       JOIN eventtype t ON e.eventtype_code = t.eventtype_code
       JOIN carnival c ON e.carn_date = c.carn_date
       WHERE UPPER(t.eventtype_desc) = UPPER('10 KM RUN')
         AND UPPER(c.carn_name)      = UPPER('RM WINTER SERIES CAULFIELD 2025')
     ),
     ( SELECT ent.entry_no
       FROM entry ent
       JOIN competitor comp ON ent.comp_no = comp.comp_no
       WHERE UPPER(comp.comp_phone) = UPPER('0422141112')
         AND ent.event_id = (
           SELECT e2.event_id
           FROM event e2
           JOIN eventtype t2 ON e2.eventtype_code = t2.eventtype_code
           JOIN carnival c2 ON e2.carn_date = c2.carn_date
           WHERE UPPER(t2.eventtype_desc) = UPPER('10 KM RUN')
             AND UPPER(c2.carn_name)      = UPPER('RM WINTER SERIES CAULFIELD 2025')
         )
     )
   ),
   (
     -- Jackson Bull 
      (SELECT e.event_id
       FROM event e
       JOIN eventtype t ON e.eventtype_code = t.eventtype_code
       JOIN carnival c ON e.carn_date = c.carn_date
       WHERE UPPER(t.eventtype_desc) = UPPER('10 KM RUN')
         AND UPPER(c.carn_name)      = UPPER('RM WINTER SERIES CAULFIELD 2025')),

      (SELECT ent.entry_no
       FROM entry ent
       JOIN competitor com ON ent.comp_no = com.comp_no
       WHERE upper(com.comp_phone) = upper('0422412524')
         AND ent.event_id = (SELECT e2.event_id 
                             FROM event e2 
                             JOIN eventtype t2 ON e2.eventtype_code = t2.eventtype_code 
                             JOIN carnival c2 ON e2.carn_date = c2.carn_date
                             WHERE UPPER(t2.eventtype_desc) = UPPER('10 KM RUN')
                             AND UPPER(c2.carn_name)      = UPPER('RM WINTER SERIES CAULFIELD 2025'))
        )
   )
 );

--select * from team;
--select * from ENTRY;

COMMIT;

--(c)

UPDATE entry SET

   -- finding the 5km run instead
      event_id = ( SELECT e5km.event_id
                  FROM event e5km
                  JOIN eventtype t5km ON e5km.eventtype_code = t5km.eventtype_code
                  JOIN carnival c5km  ON e5km.carn_date = c5km.carn_date
                  WHERE UPPER(t5km.eventtype_desc) = UPPER('5 KM RUN')
                  AND UPPER(c5km.carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')
                ),

     -- assign the next available entry_no in the 5 km event
     entry_no = ( SELECT NVL(MAX(ent.entry_no),0) + 1
                  FROM entry ent
                  WHERE ent.event_id = ( SELECT e5km.event_id
                                         FROM event e5km
                                         JOIN eventtype t5km ON e5km.eventtype_code = t5km.eventtype_code
                                         JOIN carnival c5km  ON e5km.carn_date = c5km.carn_date
                                         WHERE UPPER(t5km.eventtype_desc) = UPPER('5 KM RUN')
                                         AND UPPER(c5KM.carn_name) = upper('RM WINTER SERIES CAULFIELD 2025')
                                        )
                ),

     -- switch charity to Beyond Blue
     char_id = ( SELECT char_id
                 FROM charity
                 WHERE UPPER(char_name) = UPPER('BEYOND BLUE')
                )

--finding jackson original 10km entry
WHERE comp_no = ( SELECT comp_no
                   FROM competitor
                   WHERE upper(comp_phone) = UPPER('0422412524')
                )

AND event_id = ( SELECT e10km.event_id
                 FROM event e10km
                 JOIN eventtype t10km ON e10km.eventtype_code = t10km.eventtype_code
                 JOIN carnival c10km  ON e10km.carn_date = c10km.carn_date
                 WHERE UPPER(t10km.eventtype_desc) = UPPER('10 KM RUN')
                AND UPPER(c10km.carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')
 );

 COMMIT;

--Select * from COMPETITOR;
--select * from entry;

--(d)

-- unassign both Keith and Jackson from team
UPDATE entry SET team_id = NULL
WHERE team_id = (SELECT team_id 
                 FROM TEAM t
                 JOIN CARNIVAL c on c.CARN_DATE = t.CARN_DATE
                 WHERE UPPER(team_name) = UPPER('Super Runners')
                 AND UPPER(c.carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025'));

--delete the team entirely
DELETE from TEAM
WHERE team_id = (SELECT team_id 
                 FROM TEAM t
                 JOIN CARNIVAL c on c.CARN_DATE = t.CARN_DATE
                 WHERE UPPER(team_name) = UPPER('Super Runners')
                 AND UPPER(c.carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025'));
        
--delete keith's entry
DELETE FROM entry
WHERE comp_no = (SELECT comp_no
                 FROM competitor
                 WHERE UPPER(comp_phone) = UPPER('0422141112')
                )
AND event_id IN (SELECT e.event_id
                 FROM event e
                 JOIN carnival c ON e.carn_date = c.carn_date
                 WHERE UPPER(c.carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')
                );

--select * from competitor;
--select * from ENTRY;
--select * from team;
COMMIT;