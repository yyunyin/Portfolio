--****PLEASE ENTER YOUR DETAILS BELOW****
--T4-rm-mods.sql

--Student ID: 35103108
--Student Name: Foo Yun Yin

/* Comments for your marker:

-- Populated the new charityshare table with the past carnival's charity proceeds to maintain consistency across past and future records.


*/

--(a)
ALTER TABLE competitor
Add comp_completed_events NUMBER(6) DEFAULT 0 NOT NULL;

UPDATE competitor c
SET comp_completed_events = (SELECT COUNT(*)
                             FROM entry e 
                             WHERE e.comp_no = c.comp_no
                             AND e.entry_starttime is NOT NULL
                             AND e.entry_finishtime is NOT NULL
                             AND e.entry_finishtime is NOT NULL);

DESC competitor;

SELECT comp_no, comp_fname, comp_lname, comp_completed_events
FROM competitor
ORDER BY comp_no;

COMMIT;


--(b)
DROP TABLE charityshare CASCADE CONSTRAINTS PURGE;

CREATE TABLE charityshare (
    comp_no NUMBER(3) NOT NULL,
    carn_date DATE NOT NULL,
    char_id NUMBER(3) NOT NULL,
    char_share NUMBER(5, 2) NOT NULL
);

ALTER TABLE charityshare ADD CONSTRAINT charityshare_pk PRIMARY KEY (comp_no, carn_date, char_id);

ALTER TABLE charityshare 
    ADD CONSTRAINT chk_char_share_percentage
        CHECK(char_share BETWEEN 0 AND 100);

ALTER TABLE charityshare
    ADD CONSTRAINT competitor_charityshare_fk FOREIGN KEY ( comp_no )
        REFERENCES competitor ( comp_no );

ALTER TABLE charityshare
    ADD CONSTRAINT carnival_charityshare_fk FOREIGN KEY ( carn_date )
        REFERENCES carnival ( carn_date );

ALTER TABLE charityshare
    ADD CONSTRAINT charity_charityshare_fk FOREIGN KEY ( char_id )
        REFERENCES charity ( char_id );

COMMENT ON COLUMN charityshare.comp_no IS
    'Unique Identifier for a competitor';

COMMENT ON COLUMN charityshare.carn_date IS
    'Date of carnival (unique identifier)';

COMMENT ON COLUMN charityshare.char_id IS
    'Charity unique identifier';

COMMENT ON COLUMN charityshare.char_share IS
    'Percentage of a competitor''s carnival fundraising allocated to this charity (0-100)';

--adding existing charities into it as 100% for each to maintain consistency across past and future records.

INSERT INTO charityshare (comp_no, carn_date, char_id, char_share)
SELECT en.comp_no, ev.carn_date, en.char_id, 100
FROM entry en
JOIN event ev on ev.event_id = en.EVENT_ID
WHERE en.char_id is NOT NULL
GROUP BY en.comp_no, ev.carn_date, en.char_id;

DELETE FROM charityshare 
WHERE comp_no = (SELECT comp_no FROM COMPETITOR
                 WHERE UPPER(comp_phone) = UPPER('0422412524'))
AND carn_date = (SELECT carn_date from carnival
                 WHERE UPPER(carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025'));

-- editing Jackson Bull's entries
INSERT INTO charityshare VALUES(
    (SELECT comp_no FROM competitor
     WHERE UPPER(comp_phone) = UPPER('0422412524')),
     
     (SELECT carn_date FROM carnival
     WHERE UPPER(carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')),

     (SELECT char_id from charity
      WHERE UPPER(char_name) = UPPER('RSPCA')),

    70
);

INSERT INTO charityshare VALUES(
    (SELECT comp_no FROM competitor
     WHERE UPPER(comp_phone) = UPPER('0422412524')),
     
     (SELECT carn_date FROM carnival
     WHERE UPPER(carn_name) = UPPER('RM WINTER SERIES CAULFIELD 2025')),

     (SELECT char_id from charity
      WHERE UPPER(char_name) = UPPER('Beyond Blue')),

    30
);

DESC charityshare;
SELECT
  comp_no,
  TO_CHAR(carn_date,'DD-MON-YYYY') AS carn_date,
  char_id,
  char_share
FROM charityshare
ORDER BY carn_date, comp_no, char_id;

COMMIT;