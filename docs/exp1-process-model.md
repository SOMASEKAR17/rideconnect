# Experiment 1: Analysis and Identification of Suitable Process Models

**BCSE301P Software Engineering Lab**

Name: Somasekar Naidu L

Reg. No: 24BCE0912

Project: RideConnect - Peer-to-Peer Campus Ride Sharing

Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore

Lab slot / batch: [PLACEHOLDER: your lab slot, e.g. L31+L32]

Date of experiment: 9 December 2026

Repository: https://github.com/SOMASEKAR17/rideconnect  (tag: exp1-final)

## 1. Experiment Number, Title and Date

Experiment 1 of 10 - Analysis and identification of suitable process models. Lab session 1 (2 hours), 9 December 2026.

## 2. Aim

To analyse the characteristics of our team project, RideConnect, and select the most suitable software process model for it, with a written justification backed by a weighted decision matrix.

### 2.1 Expected outcomes

- Compare classical, evolutionary and agile process models, including models outside the lab manual's list.
- Identify the project factors that decide which model fits RideConnect.
- Justify the choice with a weighted decision matrix built in a spreadsheet.
- Tailor the chosen model to a 4-person student team and map it to Experiments 2 to 10.
- Set up the team repository and the first product backlog on a team board.

## 3. Tools Used

![Figure 1. Tools used (Google Sheets)](exp1-process-model/screenshots/t01_tools.jpg)

*Figure 1. Tools used (Google Sheets)*

## 4. Brief Theory

A software process model is the agreed order of activities a team follows to turn an idea into working software, along with what each activity produces. The model decides when requirements are fixed, when users see the product, how risk is handled and how much is written down. No single model suits every project, so the choice depends on how clear and stable the requirements are, how risky the technology is, how often users can give feedback and how much documentation is needed.

Classical models such as Waterfall and the V-Model run each phase once and in order. They are easy to manage and leave a clear paper trail, but they handle change badly because users only see the product at the end. Evolutionary models deal with uncertainty by building the system in pieces. Incremental delivery ships planned slices of features, prototyping uses quick mock-ups to pin down unclear requirements, and the Spiral model repeats plan-risk-build-evaluate cycles with risk analysis at the centre of every loop.

Agile models go further and treat change as normal. Scrum delivers a working increment every sprint and relies on frequent feedback. XP adds engineering practices such as test-first development and pair programming, and Kanban limits work in progress on a visual board. Two agile methods outside the manual's list are also relevant here. Rapid Application Development (RAD) builds quickly from prototypes and reusable components with heavy user involvement. Feature-Driven Development (FDD) starts with an overall domain model and a list of small client-valued features, then designs and builds the system feature by feature in short iterations, tracking each feature through six milestones. FDD is the only agile method in our shortlist that puts modelling at the centre, which matters for a lab where UML models are produced in almost every experiment.

## 5. Procedure Followed

1. Wrote a one-paragraph description of RideConnect: its users, the problem it solves and its main features (Section 6.2). Listed the actors and external systems.
2. Rated the project from 1 to 5 on the six factors given in the manual and wrote a one-line reason for each (Section 6.3). All tables in this record, and the bar chart of the scores, were made in Google Sheets.
3. Listed the datasets the project will need for matching, fare split and load testing (Section 6.4).
4. Shortlisted six models: four from the manual (Waterfall, Incremental, Spiral, Scrum) and two from outside it (RAD and FDD).
5. Agreed on six selection criteria and their weights, adding up to 100.
6. Scored each model from 1 to 5 against each criterion for RideConnect specifically.
7. Calculated the weighted score of each model in Google Sheets using SUMPRODUCT(weights, scores)/100, checked it by hand and plotted the scores as a bar chart (Section 6.6).
8. Selected the model with the best score (FDD, 4.10) and wrote the justification (Section 6.7).
9. Tailored FDD to the team: iteration length, roles, meetings, artefacts for Experiments 2 to 10 and tools (Section 6.8).
10. Created the GitHub repository, uploaded all files, created the team board with 12 user stories and tagged the final state as exp1-final.

**Deviations from the manual:**

- RideConnect is our own project proposal, not one of the 12 listed projects. The manual allows this if the faculty approves it in Lab 1.
- The shortlist includes two models that are not in the manual's background table (RAD and FDD). FDD scored highest and is the selected model.
- The board uses the GitHub Kanban template columns (Backlog, Ready, In progress, In review, Done). "Ready" plays the role of the manual's "Sprint" column and holds the features planned for the current iteration.

> **TO DO: Faculty approval for an own project**
>
> 1. Show the Section 6.2 description to Prof Anil Kumar K during the lab.
> 2. Once approved, write "Approved by faculty on <date>" here and remove this box.
> 3. If the faculty asks for changes in scope, update Section 6.2 and the README in the repository.

## 6. Outputs

This section follows the report template given in the manual (items 1 to 8), followed by the deliverables.

### 6.1 Project Title, Team Members and Roles

Project title: RideConnect - Peer-to-Peer Campus Ride Sharing.

![Figure 2. Team members and roles (Google Sheets)](exp1-process-model/screenshots/t02_team.jpg)

*Figure 2. Team members and roles (Google Sheets)*

> **TO DO: Fill in the team table**
>
> 1. Agree on roles with your team: Product owner, Architect, Quality lead, Scrum master and repository owner (the manual's four roles; they rotate every three experiments).
> 2. Replace each placeholder row with the member's name, reg. no and role.
> 3. Make the same change in the Team table of README.md in the repository (open the file on GitHub, click the pencil icon, edit, Commit changes).
> 4. Add your teammates as collaborators: repository Settings > Collaborators > Add people.

### 6.2 Project Description

RideConnect is a peer-to-peer ride sharing system for VIT Vellore. Many students and staff already drive to the same places, such as Katpadi railway station, Chennai airport, CMC hospital or home for the weekend, while others pay for a full cab or wait for a bus to make the same trip. RideConnect lets a verified driver from the campus post an offer with the route, departure time and free seats, and lets riders going the same way find the offer, book a seat and pay their share of the trip cost inside the app. It works like Uber without the fleet: every driver is a member of the campus, every trip is shared, and the cost is split instead of charged by a company. The main features are driver verification by an administrator, ride offers, route-based search and matching, seat booking with capacity limits, fare split and payment through a payment gateway, live trip tracking with an SOS button that alerts the campus security office, ratings for both sides and notifications for every booking change. The feature that makes the design interesting is the matching: a rider must be matched to drivers whose route passes near the pickup and drop points within a detour limit, in real time, while seats are being booked by others. Surge pricing, commercial drivers and insurance claims are out of scope for this semester.

The system has four human or organisational actors (rider, driver, administrator, campus security office) and three external systems (payment gateway, maps and routing service, notification service), which meets the manual's rule of at least four actors and one external system.

### 6.3 Project Characteristics

![Figure 3. Project characteristics of RideConnect (Google Sheets)](exp1-process-model/screenshots/t03_characteristics.jpg)

*Figure 3. Project characteristics of RideConnect (Google Sheets)*

### 6.4 Datasets Identified

RideConnect needs location and trip data to design and test the matcher and the fare split. We will use one dataset of our own and three public ones.

![Figure 4. Datasets identified for RideConnect (Google Sheets)](exp1-process-model/screenshots/t04_datasets.jpg)

*Figure 4. Datasets identified for RideConnect (Google Sheets)*

### 6.5 Models Considered

![Figure 5. Models considered (Google Sheets)](exp1-process-model/screenshots/t05_models.jpg)

*Figure 5. Models considered (Google Sheets)*

V-Model, Prototyping, RUP, XP and Kanban were also looked at but not shortlisted. The V-Model and RUP are too heavy for a 4-person team, prototyping alone does not cover building the full system, XP depends on pair programming which our timetables make hard, and Kanban suits support work more than a new product with a fixed semester.

### 6.6 Weighted Decision Matrix

Criteria and weights (agreed by the team, total 100):

![Figure 6. Selection criteria and weights (Google Sheets)](exp1-process-model/screenshots/t06_weights.jpg)

*Figure 6. Selection criteria and weights (Google Sheets)*

Scores (1 = poor fit, 5 = excellent fit for RideConnect):

![Figure 7. Weighted decision matrix with SUMPRODUCT formulas (Google Sheets)](exp1-process-model/screenshots/t07_matrix.jpg)

*Figure 7. Weighted decision matrix with SUMPRODUCT formulas (Google Sheets)*

**Calculation: weighted score = sum of (weight x score) / 100.**

![Figure 8. Weighted score working for each model (Google Sheets)](exp1-process-model/screenshots/t09_working.jpg)

*Figure 8. Weighted score working for each model (Google Sheets)*

![Figure 9. Bar chart of the weighted score of each model (Google Sheets)](exp1-process-model/screenshots/t08_chart.jpg)

*Figure 9. Bar chart of the weighted score of each model (Google Sheets)*

The Google Sheet computes each score with =SUMPRODUCT($B$5:$B$10, C5:C10)/100 and picks the best model with INDEX/MATCH, so changing any weight or score updates the decision straight away.

### 6.7 Selected Model and Justification

**Selected model: Feature-Driven Development (FDD), weighted score 4.10. Scrum came second with 3.80, a gap of 0.30.**

Reasons tied to RideConnect:

1. RideConnect is built around a clear domain (rider, driver, vehicle, ride offer, booking, payment, rating, SOS alert). FDD's first step is to model exactly this domain, and that model feeds the ERD in Experiment 3 and the class diagram in Experiment 6 directly. Scrum has no step for this, which is why it scored 2 on traceability against FDD's 5.
2. The risky parts of the system (route matching, payments and SOS) get a design inspection before any code is written and a code inspection before they are merged. That is stronger risk control than Scrum or RAD give, without the heavy risk-analysis cycles of the Spiral model.
3. Requirements will change after pilot rides. In FDD a change becomes a new or modified feature in the feature list and is planned into the next 2-week iteration, so change is handled without redoing the whole plan.
4. Features are small (each finishes inside one iteration), so a working piece reaches pilot users every two weeks. Students can try the offer-and-book flow early and their feedback goes back into the feature list.
5. Progress is measured per feature using six fixed milestones, which makes it easy for the faculty and the team to see how far each part of RideConnect has got at every lab.

Why not Scrum: Scrum is the best at absorbing change and feedback, but it says nothing about modelling or design review. For a course where six of ten experiments are models, and a product with payment and safety features, that gap matters more than the small advantage Scrum has on feedback. We keep two Scrum habits inside FDD: a demo to pilot users at the end of every iteration and a short retrospective.

### 6.8 Tailoring FDD for Our Team

Iteration length: 2 weeks. Iteration 0 (weeks 1 and 2) runs the three project-wide processes once: develop an overall model, build the feature list and plan by feature. A short clickable UI prototype of the booking flow is shown to pilot users in Iteration 0 so the screens are agreed before the build starts. Iterations 1 to 6 repeat design by feature and build by feature for one or two feature sets each.

Roles. FDD roles are mapped onto the four lab roles so nobody holds more than two:

![Figure 10. FDD roles mapped to lab roles (Google Sheets)](exp1-process-model/screenshots/t10_roles.jpg)

*Figure 10. FDD roles mapped to lab roles (Google Sheets)*

Meetings (ceremonies):

![Figure 11. Meetings (ceremonies) (Google Sheets)](exp1-process-model/screenshots/t11_meetings.jpg)

*Figure 11. Meetings (ceremonies) (Google Sheets)*

![Figure 12. FDD milestones used to track each feature (Google Sheets)](exp1-process-model/screenshots/t12_milestones.jpg)

*Figure 12. FDD milestones used to track each feature (Google Sheets)*

Artefacts we will produce in Experiments 2 to 10:

![Figure 13. Artefacts for Experiments 2 to 10 (Google Sheets)](exp1-process-model/screenshots/t14_artefacts.jpg)

*Figure 13. Artefacts for Experiments 2 to 10 (Google Sheets)*

![Figure 14. Iteration plan for the semester (Google Sheets)](exp1-process-model/screenshots/t13_iteration.jpg)

*Figure 14. Iteration plan for the semester (Google Sheets)*

Tools: GitHub repository with protected main branch and pull requests, GitHub Projects board, draw.io for diagrams, Modelio for UML, Google Sheets, ProjectLibre, MySQL Workbench, JUnit, Selenium, JMeter and GitHub Actions for CI. Branches are named after the backlog item, for example feature/us-03-book-seat, and commits follow the format docs(exp1): message.

### 6.9 Risks of the Chosen Model and How We Will Reduce Them

![Figure 15. Risks of FDD and how we reduce them (Google Sheets)](exp1-process-model/screenshots/t15_risks.jpg)

*Figure 15. Risks of FDD and how we reduce them (Google Sheets)*

### 6.10 Team Board and First Product Backlog

The board is a GitHub Project linked to the repository, with columns Backlog, Ready, In progress, In review and Done. Each user story is a GitHub issue (#1 to #12) and also an FDD feature.

![Figure 16. First product backlog: user stories US-01 to US-12 (Google Sheets)](exp1-process-model/screenshots/t16_stories.jpg)

*Figure 16. First product backlog: user stories US-01 to US-12 (Google Sheets)*

![Figure 17. Team board on GitHub Projects (RideConnect board) with all 12 user stories; US-02 and US-09 are in Ready for Iteration 1](exp1-process-model/screenshots/g01_board.jpg)

*Figure 17. Team board on GitHub Projects (RideConnect board) with all 12 user stories; US-02 and US-09 are in Ready for Iteration 1*

![Figure 18. RideConnect repository on GitHub with the README showing name and reg. no](exp1-process-model/screenshots/g03_repo.jpg)

*Figure 18. RideConnect repository on GitHub with the README showing name and reg. no*

## 7. Consistency Check Against Earlier Experiments

This is the first experiment, so there are no earlier outputs to check against. It sets the baseline that later experiments must stay consistent with:

- Actor names: Rider, Driver, Administrator, Campus Security Office, Payment Gateway, Maps and Routing Service, Notification Service (Section 6.2). The same names will be used in the DFDs, use case diagram and sequence diagrams.
- Domain classes: Rider, Driver, Vehicle, RideOffer, Booking, Payment, Rating, SOSAlert. These seed the ERD (Exp 3) and class diagram (Exp 6).
- Feature sets and user stories US-01 to US-12: every later model should trace back to at least one of them.
- Scope: surge pricing, commercial drivers and insurance claims stay out of every model.

## 8. Result

The characteristics of RideConnect, a peer-to-peer campus ride sharing system, were analysed on six factors, and six process models were compared with a weighted decision matrix. Feature-Driven Development scored highest (4.10 out of 5, ahead of Scrum at 3.80) because RideConnect has a clear domain to model, risky features that need design and code inspection, and a lab that produces UML models in most experiments. FDD was tailored to a 4-person team with 2-week iterations, mapped roles, a fixed set of meetings and a plan of artefacts for Experiments 2 to 10. The repository, the Google Sheets workbook with every table and the score chart, a sample dataset and a team board with 12 user stories were created and tagged as exp1-final.

## 9. Repository Link and Tag

Repository: https://github.com/SOMASEKAR17/rideconnect

Tag for this experiment: exp1-final

Report (Markdown): docs/exp1-process-model.md

Report (Word): docs/exp1-process-model/exp1-process-model.docx

Tables and chart (Google Sheets copy): docs/exp1-process-model/rideconnect-exp1-tables.xlsx

Desktop screenshots: docs/exp1-process-model/screenshots/

Team board: https://github.com/users/SOMASEKAR17/projects/1

## 10. AI-Use Declaration

> **TO DO: AI-use declaration (required by the lab rules if any assistant was used)**
>
> 1. The lab rules ask you to record each use of an AI assistant: the prompt you gave, what you accepted, what you corrected and why.
> 2. If you used an assistant for any part of this experiment, write one short entry per use in the format: Prompt / What I accepted / What I changed and why.
> 3. If you did not use one, write "None".
> 4. Make the same change in docs/exp1-process-model.md in the repository before the faculty checks the exp1-final tag (edit the file on GitHub, then move the tag as described in Appendix B).

## Appendix A. Viva Preparation

**Q1. Why is the waterfall model a poor fit for most web applications today?**

Web applications change often and users expect to see and use them early. Waterfall fixes requirements at the start and shows nothing until the end, so late changes are expensive and feedback comes too late.

**Q2. How does the V-Model link each development phase to a test level?**

Each phase on the left side has a matching test level on the right: requirements with acceptance testing, system design with system testing, architecture with integration testing and module design with unit testing. Test plans are written during the matching phase.

**Q3. What is the difference between incremental and iterative development?**

Incremental development adds new pieces of functionality in each delivery. Iterative development revisits and improves the same part in repeated cycles. Most modern methods, FDD included, do both.

**Q4. Why is risk analysis central to the spiral model?**

Every loop of the spiral starts by finding the biggest risks and deciding how to reduce them, for example with a prototype. The risk decides what is built next and whether the project should continue.

**Q5. When should a prototype be thrown away rather than evolved?**

When it was built quickly only to clarify requirements, with shortcuts in code quality, structure or security. Evolving it would carry those shortcuts into the product.

**Q6. Name the three Scrum roles, the five events and the three artefacts.**

Roles: Product Owner, Scrum Master, Developers. Events: the Sprint, Sprint Planning, Daily Scrum, Sprint Review, Sprint Retrospective. Artefacts: Product Backlog, Sprint Backlog, Increment.

**Q7. Which XP practices support quality, and how?**

Test-first development catches defects as code is written, pair programming gives continuous review, continuous integration finds integration problems early, refactoring keeps the design clean and small releases give quick feedback.

**Q8. Can a team combine two process models? Give an example.**

Yes. We use FDD with two Scrum practices added: an end-of-iteration demo to users and a retrospective. Another common example is Scrum with a prototyping Sprint 0.

**Q9. (Extra) What are the five processes of FDD?**

Develop an overall model, build a feature list, plan by feature, design by feature and build by feature. The first three run once; the last two repeat for each feature set.

## Appendix B. Before Submission - Checklist of Things to Do

> **TO DO: Finish these steps yourself**
>
> 1. Fill in every [PLACEHOLDER] in this record: lab slot, Word version, team table (Section 6.1), faculty approval (Section 5) and the AI-use declaration (Section 10).
> 2. Update README.md on GitHub with the team table (open the file, pencil icon, edit, Commit changes).
> 3. Upload the edited record: in the repository open docs/exp1-process-model/, choose Add file > Upload files, drop the new exp1-process-model.docx, and commit with the message "docs(exp1): final record".
> 4. Move the exp1-final tag to the latest commit so the faculty sees the final version: open Releases, edit the "Experiment 1" release, delete it together with its tag (Releases > ... > Delete, then Tags > exp1-final > Delete), then Draft a new release with tag exp1-final on main.
> 5. Open the team board (Projects tab of the repository) and check that all 12 stories show; US-09 and US-02 should sit in Ready for Iteration 1 (drag a card to move it).
> 6. The board is private when created. So the faculty can open it: on the board click the ... menu (top right) > Settings > Danger zone > Visibility > Public.
> 7. Print or export the record to PDF if your faculty wants a printed copy (File > Save as > PDF in Word).
