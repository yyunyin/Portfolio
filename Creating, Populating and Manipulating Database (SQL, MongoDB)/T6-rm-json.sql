/*****PLEASE ENTER YOUR DETAILS BELOW*****/
--T6-rm-json.sql

--Student ID: 35103108
--Student Name: Foo Yun Yin


/* Comments for your marker:




*/


-- PLEASE PLACE REQUIRED SQL SELECT STATEMENT FOR THIS PART HERE
-- ENSURE that your query is formatted and has a semicolon
-- (;) at the end of this answer

SELECT JSON_ARRAYAGG(
  JSON_OBJECT(
    '_id' VALUE t.team_id,
    'carn_name' VALUE c.carn_name,
    'carn_date' VALUE TO_CHAR(c.carn_date,'DD-Mon-YYYY'),
    'team_name' VALUE t.team_name,
    'team_leader' VALUE JSON_OBJECT(
                            'name'  VALUE leader.comp_fname || ' ' || leader.comp_lname,
                            'phone' VALUE leader.comp_phone,
                            'email' VALUE leader.comp_email
                                   ),
    'team_no_of_members' VALUE (SELECT COUNT(*)
                                FROM entry me
                                WHERE me.team_id = t.team_id),
    'team_members' VALUE (SELECT JSON_ARRAYAGG(
                    JSON_OBJECT(
                        'competitor_name'  VALUE NVL(mem_comp.comp_fname,'-') || ' ' || NVL(mem_comp.comp_lname,'-'),
                        'competitor_phone' VALUE mem_comp.comp_phone,
                        'event_type'       VALUE mem_evt.eventtype_desc,
                        'entry_no'         VALUE mem_en.entry_no,
                        'starttime'        VALUE NVL(TO_CHAR(mem_en.entry_starttime,'HH24:MI:SS'),'-'),
                        'finishtime'       VALUE NVL(TO_CHAR(mem_en.entry_finishtime,'HH24:MI:SS'),'-'),
                        'elapsedtime'      VALUE NVL(TO_CHAR(mem_en.entry_elapsedtime,'HH24:MI:SS'),'-')
                                )
                                                )
      FROM entry mem_en JOIN competitor mem_comp ON mem_comp.comp_no = mem_en.comp_no
      JOIN event mem_event ON mem_event.event_id = mem_en.event_id
      JOIN eventtype  mem_evt ON mem_evt.eventtype_code = mem_event.eventtype_code
      WHERE mem_en.team_id = t.team_id
                        )
                )
                    ) AS all_teams_json

FROM team t
JOIN carnival c ON t.carn_date = c.carn_date

-- leader
JOIN entry lead_e ON lead_e.event_id = t.event_id
AND lead_e.entry_no = t.entry_no
JOIN competitor leader ON leader.comp_no = lead_e.comp_no

GROUP BY
  t.team_id,
  c.carn_name,
  c.carn_date,
  t.team_name,
  leader.comp_fname,
  leader.comp_lname,
  leader.comp_phone,
  leader.comp_email

ORDER BY
  t.team_id
;
