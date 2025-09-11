// *****PLEASE ENTER YOUR DETAILS BELOW*****
// T6-rm-mongo.mongodb.js

// Student ID: 35103108
// Student Name: Foo Yun Yin

// Comments for your marker:

// ===================================================================================
// DO NOT modify or remove any of the comments below (items marked with //)
// ===================================================================================

// Use (connect to) your database - you MUST update xyz001
// with your authcate username

use("yfoo0025");

// (b)
// PLEASE PLACE REQUIRED MONGODB COMMAND TO CREATE THE COLLECTION HERE
// YOU MAY PICK ANY COLLECTION NAME
// ENSURE that your query is formatted and has a semicolon
// (;) at the end of this answer

// Drop collection

db.teamslist.drop();

// Create collection and insert documents

db.teamslist.insertMany([
    {"_id":1,"carn_name":"RM Spring Series Clayton 2024","carn_date":"22-Sep-2024","team_name":"Wildcats","team_leader":{"name":"Helena Foster","phone":"0488273195","email":"helenafoster@gmail.com"},"team_no_of_members":3,"team_members":[{"competitor_name":"Helena Foster","competitor_phone":"0488273195","event_type":"5 Km Run","entry_no":1,"starttime":"09:30:29","finishtime":"10:06:27","elapsedtime":"00:35:38"},{"competitor_name":"Peter Reynolds","competitor_phone":"0427194916","event_type":"5 Km Run","entry_no":2,"starttime":"09:33:48","finishtime":"10:24:35","elapsedtime":"00:50:47"},{"competitor_name":"Josefina Retondo","competitor_phone":"0489302056","event_type":"5 Km Run","entry_no":3,"starttime":"09:30:02","finishtime":"10:03:35","elapsedtime":"00:33:33"}]},
    {"_id":2,"carn_name":"RM Spring Series Clayton 2024","carn_date":"22-Sep-2024","team_name":"Gogoboi","team_leader":{"name":"Karen Walters","phone":"0488164917","email":"karenwalters@gmail.com"},"team_no_of_members":2,"team_members":[{"competitor_name":"Karen Walters","competitor_phone":"0488164917","event_type":"10 Km Run","entry_no":1,"starttime":"08:40:30","finishtime":"-","elapsedtime":"-"},{"competitor_name":"Grace Connor","competitor_phone":"0472831692","event_type":"10 Km Run","entry_no":2,"starttime":"08:40:30","finishtime":"09:50:35","elapsedtime":"01:10:05"}]},
    {"_id":3,"carn_name":"RM Spring Series Caulfield 2024","carn_date":"05-Oct-2024","team_name":"Pikipoo","team_leader":{"name":"Alex Langley","phone":"0421085729","email":"alexl@gmail.com"},"team_no_of_members":3,"team_members":[{"competitor_name":"Alex Langley","competitor_phone":"0421085729","event_type":"5 Km Run","entry_no":1,"starttime":"09:03:26","finishtime":"09:48:46","elapsedtime":"00:45:20"},{"competitor_name":"Karen Walters","competitor_phone":"0488164917","event_type":"10 Km Run","entry_no":2,"starttime":"08:38:11","finishtime":"09:56:23","elapsedtime":"01:15:33"},{"competitor_name":"Alan Cho","competitor_phone":"0466284018","event_type":"21.1 Km Half Marathon","entry_no":1,"starttime":"08:20:50","finishtime":"09:33:23","elapsedtime":"01:12:33"}]},
    {"_id":4,"carn_name":"RM Spring Series Caulfield 2024","carn_date":"05-Oct-2024","team_name":"Wildcats","team_leader":{"name":"Helena Foster","phone":"0488273195","email":"helenafoster@gmail.com"},"team_no_of_members":3,"team_members":[{"competitor_name":"Helena Foster","competitor_phone":"0488273195","event_type":"5 Km Run","entry_no":2,"starttime":"09:10:56","finishtime":"09:32:46","elapsedtime":"00:21:50"},{"competitor_name":"Josefina Retondo","competitor_phone":"0489302056","event_type":"5 Km Run","entry_no":3,"starttime":"09:10:59","finishtime":"-","elapsedtime":"-"},{"competitor_name":"Marcus Lee","competitor_phone":"0482481082","event_type":"10 Km Run","entry_no":1,"starttime":"08:40:50","finishtime":"09:56:23","elapsedtime":"01:15:33"}]},
    {"_id":5,"carn_name":"RM Summer Series Caulfield 2025","carn_date":"02-Feb-2025","team_name":"Childe","team_leader":{"name":"Alan Cho","phone":"0466284018","email":"alancho@gmail.com"},"team_no_of_members":4,"team_members":[{"competitor_name":"Alan Cho","competitor_phone":"0466284018","event_type":"3 Km Community Run/Walk","entry_no":1,"starttime":"08:40:23","finishtime":"09:00:23","elapsedtime":"00:20:00"},{"competitor_name":"Liam Patel","competitor_phone":"0428951937","event_type":"3 Km Community Run/Walk","entry_no":2,"starttime":"08:30:23","finishtime":"09:00:23","elapsedtime":"00:30:00"},{"competitor_name":"Sophia Nguyen","competitor_phone":"0419476810","event_type":"5 Km Run","entry_no":1,"starttime":"08:39:23","finishtime":"09:40:56","elapsedtime":"01:01:33"},{"competitor_name":"Marcus Lee","competitor_phone":"0482481082","event_type":"5 Km Run","entry_no":2,"starttime":"08:42:23","finishtime":"09:40:56","elapsedtime":"00:58:33"}]}
    ]);


// List all documents you added

db.teamslist.find();

// (c)
// PLEASE PLACE REQUIRED MONGODB COMMAND/S FOR THIS PART HERE
// ENSURE that your query is formatted and has a semicolon
// (;) at the end of this answer


db.teamslist.find(
  { "team_members.event_type": { $in: ["5 Km Run", "10 Km Run"] } },
  {
    "_id":            0,
    "carn_date":      1,
    "carn_name":      1,
    "team_name":      1,
    "team_leader.name": 1
  });


// (d)
// PLEASE PLACE REQUIRED MONGODB COMMAND/S FOR THIS PART HERE
// ENSURE that your query is formatted and has a semicolon
// (;) at the end of this answer


// (i) Add new team

db.teamslist.deleteOne({ _id: 150 });
db.teamslist.insertOne(
    {"_id":150,"carn_name":"RM Winter Series Caulfield 2025",
    "carn_date":"29-Jun-2025",
    "team_name":"The Great Runners",
    "team_leader":{"name":"Jackson Bull",
        "phone":"0422412524",
        "email":"jacksonbull@gmail.com"},
        "team_no_of_members":1,
        "team_members":[{"competitor_name":"Jackson Bull",
                        "competitor_phone":"0422412524",
                        "event_type":"5 Km Run",
                        "entry_no":50,
                        "starttime":"-",
                        "finishtime":"-",
                        "elapsedtime":"-"}]}
);

// Illustrate/confirm changes made

db.teamslist.find({"team_name": "The Great Runners"});

// (ii) Add new team member

db.teamslist.updateOne(
    {"_id": 150},
    {"$push":
        {
            "team_members":
            {
                "competitor_name": "Steve Bull",
                "competitor_phone": "0422251427",
                "event_type": "10 Km Run",
                "entry_no": 60,
                "starttime": "-",
                "finishtime": "-",
                "elapsedtime": "-"
            }
        },
        "$inc": {
            "team_no_of_members" : 1
        }
    }
)

// Illustrate/confirm changes made

db.teamslist.find({"team_name": "The Great Runners"});
