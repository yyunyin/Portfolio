/*****PLEASE ENTER YOUR DETAILS BELOW*****/
--T5-rm-select.sql

--Student ID: 35103108
--Student Name: Foo Yun Yin


/* Comments for your marker:




*/


/* (a) */
-- PLEASE PLACE REQUIRED SQL SELECT STATEMENT FOR THIS PART HERE
-- ENSURE that your query is formatted and has a semicolon
-- (;) at the end of this answer

SELECT 
    t.team_name, 
    TO_CHAR(t.carn_date, 'DD-Mon-YYYY') AS "CARNIVAL_DATE",
    c.comp_fname || ' ' || c.comp_lname AS "TEAMLEADER",
    (SELECT COUNT(*) FROM entry e2 WHERE e2.team_id = t.team_id) AS "TEAM_NO_MEMBERS"
FROM team t
JOIN entry e ON e.event_id = t.event_id AND e.entry_no = t.entry_no
JOIN competitor c ON c.comp_no = e.comp_no
WHERE TRUNC(t.carn_date) < TRUNC(SYSDATE)
AND t.team_name IN (SELECT team_name
                    FROM team
                    WHERE TRUNC(carn_date) < TRUNC(SYSDATE)
                    GROUP BY team_name
                    HAVING COUNT(*) = (SELECT MAX(name_count)
                                        FROM ( SELECT COUNT(*) AS name_count
                                                FROM team
                                                WHERE TRUNC(carn_date) < TRUNC(SYSDATE)
                                                GROUP BY team_name)))
ORDER BY t.team_name,
         t.carn_date;


/* (b) */
-- PLEASE PLACE REQUIRED SQL SELECT STATEMENT FOR THIS PART HERE
-- ENSURE that your query is formatted and has a semicolon
-- (;) at the end of this answer

SELECT 
    et.EVENTTYPE_DESC as "EVENT",
    c.carn_name || ' held ' || TO_CHAR(c.carn_date, 'Dy DD-Mon-YYYY') as "CARNIVAL",
    RPAD(TO_CHAR(en.entry_elapsedtime, 'HH24:MI:SS'), 15, ' ')  as "Current Record",
    LPAD(comp.comp_no, 5, '0') || ' ' || comp.COMP_FNAME || ' ' || comp.COMP_LNAME AS "Competitor No and Name",
    TO_NUMBER(TO_CHAR(c.CARN_DATE, 'YYYY')) - TO_NUMBER(TO_CHAR(comp.comp_dob, 'YYYY')) AS "Age at Carnival"
FROM ( SELECT e2.EVENTTYPE_CODE, MIN(entry_elapsedtime) as best_time
       FROM entry en2
       JOIN event e2 ON e2.event_id = en2.event_id
       WHERE entry_elapsedtime is NOT NULL
       GROUP BY e2.EVENTTYPE_CODE) best_record
JOIN event ev ON ev.EVENTTYPE_CODE = best_record.EVENTTYPE_CODE
JOIN entry en on en.event_id = ev.event_id
AND en.entry_elapsedtime = best_record.best_time
JOIN EVENTTYPE et ON et.EVENTTYPE_CODE = ev.EVENTTYPE_CODE
JOIN CARNIVAL c ON c.CARN_DATE = ev.CARN_DATE
JOIN COMPETITOR comp on comp.comp_no = en.COMP_NO
ORDER BY et.EVENTTYPE_DESC, comp.comp_no;



/* (c) */
-- PLEASE PLACE REQUIRED SQL SELECT STATEMENT FOR THIS PART HERE
-- ENSURE that your query is formatted and has a semicolon
-- (;) at the end of this answer

SELECT
    c.carn_name as "Carnival Name",
    TO_CHAR (c.carn_date, 'DD-Mon-YYYY') AS "Carnival Date",
    et.eventtype_desc as "Event",
    
    CASE
        WHEN regi_count = 0 THEN RPAD('Not offered', 17, ' ')
        ELSE LPAD(TO_CHAR(regi_count), 17, ' ')
    END
    AS "Number of Entries",

    CASE
        WHEN regi_count = 0 then RPAD('', 21, ' ')
        ELSE LPAD(TO_CHAR(ROUND((regi_count/total)*100, 0)), 21, ' ')
    END 
    AS "% of Carnival Entries"

FROM (
    SELECT 
    c.carn_date, 
    et.eventtype_code, 
    COUNT(en.entry_no) AS regi_count,
    (SELECT COUNT(*)
     FROM entry e2 JOIN event ev2
     ON e2.event_id = ev2.EVENT_ID
     WHERE ev2.carn_date = c.carn_date) AS total
    FROM carnival c
    CROSS JOIN eventtype et
    LEFT JOIN event ev ON ev.carn_date = c.carn_date 
    AND ev.eventtype_code = et.eventtype_code 

    LEFT JOIN entry en ON en.event_id = ev.event_id
    GROUP BY c.carn_date, et.eventtype_code) stats

JOIN CARNIVAL c ON c.carn_date = stats.carn_date
JOIN EVENTTYPE et ON et.eventtype_code = stats.eventtype_code

ORDER BY c.carn_date, 
stats.regi_count DESC, 
et.eventtype_desc;


