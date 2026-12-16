# Experiment 1: Analysis and Identification of Suitable Process Models

**BCSE301P Software Engineering Lab**

| | |
|---|---|
| **Name** | Somasekar Naidu L |
| **Reg. No** | 24BCE0912 |
| **Project** | PeerRide - Peer-to-Peer Campus Ride Sharing |
| **Faculty** | Prof Anil Kumar K, SCOPE, VIT Vellore |
| **Lab slot / batch** | [PLACEHOLDER: your lab slot, e.g. L31+L32] |
| **Date of experiment** | 9 December 2026 |
| **Repository** | https://github.com/SOMASEKAR17/peerride  (tag: exp1-final) |

## 1. Experiment Number, Title and Date

Experiment 1 of 10 - Analysis and identification of suitable process models. Lab session 1 (2 hours), 9 December 2026.

## 2. Aim

To analyse the characteristics of our team project, PeerRide, and select the most suitable software process model for it, with a written justification backed by a weighted decision matrix.

### 2.1 Expected outcomes

- Compare classical, evolutionary and agile process models, including models outside the lab manual's list.
- Identify the project factors that decide which model fits PeerRide.
- Justify the choice with a weighted decision matrix built in a spreadsheet.
- Tailor the chosen model to a 4-person student team and map it to Experiments 2 to 10.
- Set up the team repository and the first product backlog on a team board.

## 3. Tools Used

| Tool | Version | Used for |
|---|---|---|
| Excalidraw (excalidraw.com) | 0.18 | All diagrams and diagram tables (Figures 1 to 6) |
| LibreOffice Calc | 24.2 | Decision matrix spreadsheet with formulas (opens in Excel too) |
| Microsoft Word / LibreOffice Writer | [PLACEHOLDER: your Word version] / 24.2 | This record |
| Git and GitHub (web) | github.com | Team repository, commits, tag exp1-final |
| GitHub Projects | github.com | Team board with the first product backlog |
| Python | 3.13 | Script that generates the sample campus dataset |

## 4. Brief Theory

A software process model is the agreed order of activities a team follows to turn an idea into working software, along with what each activity produces. The model decides when requirements are fixed, when users see the product, how risk is handled and how much is written down. No single model suits every project, so the choice depends on how clear and stable the requirements are, how risky the technology is, how often users can give feedback and how much documentation is needed.

Classical models such as Waterfall and the V-Model run each phase once and in order. They are easy to manage and leave a clear paper trail, but they handle change badly because users only see the product at the end. Evolutionary models deal with uncertainty by building the system in pieces. Incremental delivery ships planned slices of features, prototyping uses quick mock-ups to pin down unclear requirements, and the Spiral model repeats plan-risk-build-evaluate cycles with risk analysis at the centre of every loop.

Agile models go further and treat change as normal. Scrum delivers a working increment every sprint and relies on frequent feedback. XP adds engineering practices such as test-first development and pair programming, and Kanban limits work in progress on a visual board. Two agile methods outside the manual's list are also relevant here. Rapid Application Development (RAD) builds quickly from prototypes and reusable components with heavy user involvement. Feature-Driven Development (FDD) starts with an overall domain model and a list of small client-valued features, then designs and builds the system feature by feature in short iterations, tracking each feature through six milestones. FDD is the only agile method in our shortlist that puts modelling at the centre, which matters for a lab where UML models are produced in almost every experiment.

## 5. Procedure Followed

1. Wrote a one-paragraph description of PeerRide: its users, the problem it solves and its main features (Section 6.2). Drew the actors and external systems in Excalidraw (Figure 1).
2. Rated the project from 1 to 5 on the six factors given in the manual and wrote a one-line reason for each (Section 6.3, Figure 2).
3. Listed the datasets the project will need for matching, fare split and load testing (Section 6.4).
4. Shortlisted six models: four from the manual (Waterfall, Incremental, Spiral, Scrum) and two from outside it (RAD and FDD).
5. Agreed on six selection criteria and their weights, adding up to 100.
6. Scored each model from 1 to 5 against each criterion for PeerRide specifically.
7. Calculated the weighted score of each model in LibreOffice Calc using SUMPRODUCT(weights, scores)/100 and checked the result by hand (Section 6.6).
8. Selected the model with the best score (FDD, 4.10) and wrote the justification (Section 6.7).
9. Tailored FDD to the team: iteration length, roles, meetings, artefacts for Experiments 2 to 10 and tools (Section 6.8).
10. Created the GitHub repository, uploaded all files, created the team board with 12 user stories and tagged the final state as exp1-final.

**Deviations from the manual:**

- PeerRide is our own project proposal, not one of the 12 listed projects. The manual allows this if the faculty approves it in Lab 1.
- The shortlist includes two models that are not in the manual's background table (RAD and FDD). FDD scored highest and is the selected model.
- The board uses the GitHub Kanban template columns (Backlog, Ready, In progress, In review, Done). "Ready" plays the role of the manual's "Sprint" column and holds the features planned for the current iteration.

> **TO DO: Faculty approval for an own project**
>
> 1. Show the Section 6.2 description and Figure 1 to Prof Anil Kumar K during the lab.
> 2. Once approved, write "Approved by faculty on <date>" here and remove this box.
> 3. If the faculty asks for changes in scope, update Section 6.2 and the README in the repository.

## 6. Outputs

This section follows the report template given in the manual (items 1 to 8), followed by the deliverables.

### 6.1 Project Title, Team Members and Roles

Project title: PeerRide - Peer-to-Peer Campus Ride Sharing.

| Member | Reg. No | Role for Exp 1-3 |
|---|---|---|
| Somasekar Naidu L | 24BCE0912 | [PLACEHOLDER: role] |
| [PLACEHOLDER: member 2] | [reg. no] | [role] |
| [PLACEHOLDER: member 3] | [reg. no] | [role] |
| [PLACEHOLDER: member 4] | [reg. no] | [role] |

> **TO DO: Fill in the team table**
>
> 1. Agree on roles with your team: Product owner, Architect, Quality lead, Scrum master and repository owner (the manual's four roles; they rotate every three experiments).
> 2. Replace each placeholder row with the member's name, reg. no and role.
> 3. Make the same change in the Team table of README.md in the repository (open the file on GitHub, click the pencil icon, edit, Commit changes).
> 4. Add your teammates as collaborators: repository Settings > Collaborators > Add people.

### 6.2 Project Description

PeerRide is a peer-to-peer ride sharing system for VIT Vellore. Many students and staff already drive to the same places, such as Katpadi railway station, Chennai airport, CMC hospital or home for the weekend, while others pay for a full cab or wait for a bus to make the same trip. PeerRide lets a verified driver from the campus post an offer with the route, departure time and free seats, and lets riders going the same way find the offer, book a seat and pay their share of the trip cost inside the app. It works like Uber without the fleet: every driver is a member of the campus, every trip is shared, and the cost is split instead of charged by a company. The main features are driver verification by an administrator, ride offers, route-based search and matching, seat booking with capacity limits, fare split and payment through a payment gateway, live trip tracking with an SOS button that alerts the campus security office, ratings for both sides and notifications for every booking change. The feature that makes the design interesting is the matching: a rider must be matched to drivers whose route passes near the pickup and drop points within a detour limit, in real time, while seats are being booked by others. Surge pricing, commercial drivers and insurance claims are out of scope for this semester.

![Figure 1. PeerRide - actors and external systems (Excalidraw)](exp1-process-model/figures/fig1_context_diagram.png)

*Figure 1. PeerRide - actors and external systems (Excalidraw)*

The system has five human or organisational actors (rider, driver, administrator, campus security office) and three external systems (payment gateway, maps and routing service, notification service), which meets the manual's rule of at least four actors and one external system.

### 6.3 Project Characteristics

| Factor | Rating (1-5) | Reason |
|---|---|---|
| Requirement clarity | 3 | The booking flow is familiar from ride apps, but the matching radius, fare split and safety rules still have to be worked out with users. |
| Expected requirement change | 4 | Pilot riders and drivers will change pickup rules, cancellation policy and pricing after the first trial rides. |
| Technical risk | 4 | Live location, route matching, payments and SOS alerts all have to work together in real time. |
| Need for early delivery | 4 | A basic offer-and-book flow is wanted before the mid-semester travel weekends. |
| Availability of users for feedback | 5 | Riders and drivers are classmates and hostel residents, reachable every day. |
| Need for formal documentation or compliance | 3 | Payment, driver-verification and location records must be handled carefully under India's DPDP Act 2023, and the lab needs UML models in every experiment. |

![Figure 2. Project characteristics of PeerRide (Excalidraw)](exp1-process-model/figures/fig2_project_characteristics.png)

*Figure 2. Project characteristics of PeerRide (Excalidraw)*

### 6.4 Datasets Identified

PeerRide needs location and trip data to design and test the matcher and the fare split. We will use one dataset of our own and three public ones.

| Dataset | Source | Use in PeerRide |
|---|---|---|
| PeerRide sample campus dataset (users.csv, ride_offers.csv, ride_requests.csv) | Our repository, data/ folder (generated by generate_sample_data.py) | 40 users, 30 ride offers and 60 ride requests around VIT Vellore for unit tests of matching and fare split |
| OpenStreetMap extract, India Southern Zone (.osm.pbf) | Geofabrik download server (download.geofabrik.de/asia/india.html) | Road network around Vellore for routing, distance and detour checks |
| Transportation Network Providers - Trips | City of Chicago data portal (data.cityofchicago.org) | Real rideshare trips, including shared trips, to check matching and cost-split logic against real patterns |
| TLC Trip Record Data (High Volume FHV) | NYC Taxi and Limousine Commission (nyc.gov) | Large trip volumes for load testing the matcher in Experiment 9 |

### 6.5 Models Considered

| Model | Short description | In manual? |
|---|---|---|
| Waterfall | Requirements, design, code, test and deploy run once, in order. Simple and well documented, but users see nothing until the end. | Yes |
| Incremental | The system is delivered in planned slices of features. Early slices can be used while later ones are built. | Yes |
| Spiral | Repeated cycles of planning, risk analysis, engineering and evaluation. Strong on risk, heavy for small teams. | Yes |
| Scrum | Fixed-length sprints deliver working increments from a product backlog, with daily stand-ups, reviews and retrospectives. | Yes |
| RAD (Rapid Application Development) | Very short build cycles from prototypes and reusable components, with users involved in every cycle. Fast, but light on design and risk control. | No |
| FDD (Feature-Driven Development) | Build an overall domain model and a feature list first, then plan, design and build small features in 2-week iterations, each tracked through six milestones with design and code inspections. | No |

V-Model, Prototyping, RUP, XP and Kanban were also looked at but not shortlisted. The V-Model and RUP are too heavy for a 4-person team, prototyping alone does not cover building the full system, XP depends on pair programming which our timetables make hard, and Kanban suits support work more than a new product with a fixed semester.

### 6.6 Weighted Decision Matrix

Criteria and weights (agreed by the team, total 100):

| Criterion | Weight | Why this weight |
|---|---|---|
| Handles changing requirements | 20 | Pilot feedback will change pickup, cancellation and pricing rules. |
| Early, frequent working releases | 15 | A usable offer-and-book flow is wanted early. |
| Frequent user feedback | 15 | Students are easy to reach, so the model should use that. |
| Risk control (real-time, payments, safety) | 20 | Matching, payments and SOS are the riskiest parts of the system. |
| Fits a 4-person student team | 10 | Roles and ceremonies must be light enough for four people. |
| Model-driven design and traceability | 20 | Experiments 3 to 8 are all models; the process should produce and use them. |

Scores (1 = poor fit, 5 = excellent fit for PeerRide):

| Criterion | Weight | Waterfall | Incremental | Spiral | Scrum | RAD | FDD |
|---|---|---|---|---|---|---|---|
| Handles changing requirements | 20 | 1 | 3 | 4 | 5 | 4 | 4 |
| Early, frequent working releases | 15 | 1 | 4 | 2 | 5 | 5 | 4 |
| Frequent user feedback | 15 | 1 | 3 | 3 | 5 | 4 | 4 |
| Risk control | 20 | 2 | 3 | 5 | 3 | 2 | 4 |
| Fits a 4-person team | 10 | 4 | 4 | 2 | 3 | 3 | 3 |
| Model-driven design and traceability | 20 | 4 | 3 | 4 | 2 | 2 | 5 |
| Weighted score (out of 5) | 100 | 2.10 | 3.25 | 3.55 | 3.80 | 3.25 | 4.10 |

**Calculation: weighted score = sum of (weight x score) / 100.**

| Model | Working | Score |
|---|---|---|
| Waterfall | (20x1 + 15x1 + 15x1 + 20x2 + 10x4 + 20x4) / 100 = 210 / 100 | 2.10 |
| Incremental | (20x3 + 15x4 + 15x3 + 20x3 + 10x4 + 20x3) / 100 = 325 / 100 | 3.25 |
| Spiral | (20x4 + 15x2 + 15x3 + 20x5 + 10x2 + 20x4) / 100 = 355 / 100 | 3.55 |
| Scrum | (20x5 + 15x5 + 15x5 + 20x3 + 10x3 + 20x2) / 100 = 380 / 100 | 3.80 |
| RAD | (20x4 + 15x5 + 15x4 + 20x2 + 10x3 + 20x2) / 100 = 325 / 100 | 3.25 |
| FDD | (20x4 + 15x4 + 15x4 + 20x4 + 10x3 + 20x5) / 100 = 410 / 100 | 4.10 |

![Figure 3. Weighted decision matrix (Excalidraw)](exp1-process-model/figures/fig3_decision_matrix.png)

*Figure 3. Weighted decision matrix (Excalidraw)*

![Figure 4. Weighted score of each shortlisted model (Excalidraw)](exp1-process-model/figures/fig4_weighted_scores.png)

*Figure 4. Weighted score of each shortlisted model (Excalidraw)*

![Figure 5. Decision matrix in LibreOffice Calc (docs/exp1-process-model/decision-matrix.xlsx)](exp1-process-model/figures/fig7_matrix_spreadsheet.png)

*Figure 5. Decision matrix in LibreOffice Calc (docs/exp1-process-model/decision-matrix.xlsx)*

The spreadsheet computes each score with =SUMPRODUCT($B$6:$B$11, C6:C11)/100 and picks the best model with INDEX/MATCH, so changing any weight or score updates the decision straight away.

### 6.7 Selected Model and Justification

**Selected model: Feature-Driven Development (FDD), weighted score 4.10. Scrum came second with 3.80, a gap of 0.30.**

Reasons tied to PeerRide:

1. PeerRide is built around a clear domain (rider, driver, vehicle, ride offer, booking, payment, rating, SOS alert). FDD's first step is to model exactly this domain, and that model feeds the ERD in Experiment 3 and the class diagram in Experiment 6 directly. Scrum has no step for this, which is why it scored 2 on traceability against FDD's 5.
2. The risky parts of the system (route matching, payments and SOS) get a design inspection before any code is written and a code inspection before they are merged. That is stronger risk control than Scrum or RAD give, without the heavy risk-analysis cycles of the Spiral model.
3. Requirements will change after pilot rides. In FDD a change becomes a new or modified feature in the feature list and is planned into the next 2-week iteration, so change is handled without redoing the whole plan.
4. Features are small (each finishes inside one iteration), so a working piece reaches pilot users every two weeks. Students can try the offer-and-book flow early and their feedback goes back into the feature list.
5. Progress is measured per feature using six fixed milestones, which makes it easy for the faculty and the team to see how far each part of PeerRide has got at every lab.

Why not Scrum: Scrum is the best at absorbing change and feedback, but it says nothing about modelling or design review. For a course where six of ten experiments are models, and a product with payment and safety features, that gap matters more than the small advantage Scrum has on feedback. We keep two Scrum habits inside FDD: a demo to pilot users at the end of every iteration and a short retrospective.

### 6.8 Tailoring FDD for Our Team

![Figure 6. Feature-Driven Development tailored for PeerRide (Excalidraw)](exp1-process-model/figures/fig5_tailored_fdd.png)

*Figure 6. Feature-Driven Development tailored for PeerRide (Excalidraw)*

Iteration length: 2 weeks. Iteration 0 (weeks 1 and 2) runs the three project-wide processes once: develop an overall model, build the feature list and plan by feature. A short clickable UI prototype of the booking flow is shown to pilot users in Iteration 0 so the screens are agreed before the build starts. Iterations 1 to 6 repeat design by feature and build by feature for one or two feature sets each.

Roles. FDD roles are mapped onto the four lab roles so nobody holds more than two:

| FDD role | Lab role | What it means for us |
|---|---|---|
| Chief architect | Architect | Owns the overall domain model and leads design inspections |
| Project manager / release manager | Scrum master and repository owner | Runs the board, merges to main, tags each experiment |
| Chief programmers | Architect and Quality lead (rotating) | Each leads a small feature team for the features in an iteration |
| Class owners | All four members | Each member owns a set of classes and reviews changes to them |
| Domain experts | Product owner plus 6 pilot users | Explain how campus trips really work; attend demos |

Meetings (ceremonies):

| Meeting | When | Length | Output |
|---|---|---|---|
| Domain walkthrough | Once, Iteration 0 | 90 min | Overall domain object model |
| Feature planning | Start of each iteration | 45 min | Features moved from Backlog to Ready, with owners |
| Design inspection | Per feature, before coding | 30 min | Approved sequence diagram, updated class model |
| Code inspection | Per feature, on the pull request | as needed | Reviewed and merged pull request |
| Progress check | Weekly | 20 min | Milestone percentages updated on the board |
| Demo to pilot users | End of each iteration | 30 min | Feedback logged as new or changed features |
| Retrospective | End of each iteration | 15 min | One or two process improvements |

Artefacts we will produce in Experiments 2 to 10:

| Exp | Artefact | How it fits FDD |
|---|---|---|
| 2 | WBS, ProjectLibre plan and Gantt chart | WBS organised by feature set; dates come from "plan by feature" |
| 3 | ERD and schema.sql | Derived from the overall domain model |
| 4 | Level 0-2 DFDs and data dictionary | Data flows of matching, booking and payment |
| 5 | State and activity diagrams | Ride offer and booking life cycles; matching activity |
| 6 | Use case and class diagrams | Refines the domain model; assigns class owners |
| 7 | Sequence and communication diagrams | The "design by feature" package for each feature |
| 8 | Component and deployment diagrams | Architecture for the matcher, payments and notifications |
| 9 | JUnit, Selenium and JMeter tests | Unit tests per feature; load test of the matcher |
| 10 | UI screens | Built from the Iteration 0 prototype |

![Figure 7. Iteration plan for the semester (Excalidraw)](exp1-process-model/figures/fig6_iteration_plan.png)

*Figure 7. Iteration plan for the semester (Excalidraw)*

Tools: GitHub repository with protected main branch and pull requests, GitHub Projects board, Excalidraw and draw.io for diagrams, Modelio for UML, LibreOffice Calc, ProjectLibre, MySQL Workbench, JUnit, Selenium, JMeter and GitHub Actions for CI. Branches are named after the backlog item, for example feature/us-03-book-seat, and commits follow the format docs(exp1): message.

### 6.9 Risks of the Chosen Model and How We Will Reduce Them

| Risk | How we reduce it |
|---|---|
| The overall model made in Iteration 0 is wrong or incomplete. | Walk through it with pilot users; update it at every design inspection; keep it versioned in the repository. |
| FDD gives less direct user feedback than Scrum. | Demo to pilot users at the end of every iteration; log feedback straight into the feature list. |
| FDD roles are designed for bigger teams. | Merge roles as in Section 6.8; no one holds more than two; rotate every three experiments as the lab rules say. |
| A feature grows too big to finish in one iteration. | Rule: if a feature cannot be done in 2 weeks, split it before planning. |
| Real-time matching may be too slow. | Technical spike in Iteration 1 using the sample dataset; JMeter load test in Experiment 9. |
| Payment and personal location data. | Use the payment gateway's sandbox only; never store card data; keep location history only for the duration of a trip. |
| A class owner is absent and blocks changes to their classes. | Every class has a second reviewer who knows it. |

### 6.10 Team Board and First Product Backlog

The board is a GitHub Project linked to the repository, with columns Backlog, Ready, In progress, In review and Done. Each user story is a GitHub issue (#1 to #12) and also an FDD feature.

| ID | User story | Feature set |
|---|---|---|
| US-01 | As a rider, I want to search rides going my way so that I can find a seat | Search and matching |
| US-02 | As a driver, I want to post a ride offer with time, route and seats so that others can join | Ride offers |
| US-03 | As a rider, I want to book a seat and get a confirmation so that my seat is held | Booking and seats |
| US-04 | As a driver, I want to accept or reject booking requests so that I decide who rides with me | Booking and seats |
| US-05 | As a rider, I want to see my share of the fare before booking so that I know what I pay | Payments and fare split |
| US-06 | As a rider, I want to pay my share through UPI or card so that I do not have to handle cash | Payments and fare split |
| US-07 | As a rider, I want to track the driver's live location so that I reach the pickup point on time | Live trip and SOS |
| US-08 | As a rider or driver, I want an SOS button that alerts campus security with my location so that I get help fast | Live trip and SOS |
| US-09 | As an administrator, I want to verify driver licence and vehicle documents so that only verified peers can offer rides | Accounts and verification |
| US-10 | As a rider, I want to rate the driver after the trip so that others can trust good drivers | Ratings and notifications |
| US-11 | As a driver, I want to rate riders so that no-shows are discouraged | Ratings and notifications |
| US-12 | As a user, I want notifications when a booking is made, changed or cancelled so that I stay informed | Ratings and notifications |

![Figure 8. Team board on GitHub Projects (Kanban layout) with the first user stories; US-09 is in Ready for Iteration 1](exp1-process-model/figures/fig8_team_board.png)

*Figure 8. Team board on GitHub Projects (Kanban layout) with the first user stories; US-09 is in Ready for Iteration 1*

![Figure 9. Product backlog: user stories US-01 to US-12 as GitHub issues in the repository](exp1-process-model/figures/fig9_backlog_issues.png)

*Figure 9. Product backlog: user stories US-01 to US-12 as GitHub issues in the repository*

![Figure 10. Team repository on GitHub with the README, data and Experiment 1 files](exp1-process-model/figures/fig10_github_repository.png)

*Figure 10. Team repository on GitHub with the README, data and Experiment 1 files*

## 7. Consistency Check Against Earlier Experiments

This is the first experiment, so there are no earlier outputs to check against. It sets the baseline that later experiments must stay consistent with:

- Actor names: Rider, Driver, Administrator, Campus Security Office, Payment Gateway, Maps and Routing Service, Notification Service (Figure 1). The same names will be used in the DFDs, use case diagram and sequence diagrams.
- Domain classes: Rider, Driver, Vehicle, RideOffer, Booking, Payment, Rating, SOSAlert. These seed the ERD (Exp 3) and class diagram (Exp 6).
- Feature sets and user stories US-01 to US-12: every later model should trace back to at least one of them.
- Scope: surge pricing, commercial drivers and insurance claims stay out of every model.

## 8. Result

The characteristics of PeerRide, a peer-to-peer campus ride sharing system, were analysed on six factors, and six process models were compared with a weighted decision matrix. Feature-Driven Development scored highest (4.10 out of 5, ahead of Scrum at 3.80) because PeerRide has a clear domain to model, risky features that need design and code inspection, and a lab that produces UML models in most experiments. FDD was tailored to a 4-person team with 2-week iterations, mapped roles, a fixed set of meetings and a plan of artefacts for Experiments 2 to 10. The repository, the decision matrix spreadsheet, the Excalidraw diagrams, a sample dataset and a team board with 12 user stories were created and tagged as exp1-final.

## 9. Repository Link and Tag

| | |
|---|---|
| **Repository** | https://github.com/SOMASEKAR17/peerride |
| **Tag for this experiment** | exp1-final |
| **Report (Markdown)** | docs/exp1-process-model.md |
| **Report (Word)** | docs/exp1-process-model/exp1-process-model.docx |
| **Decision matrix spreadsheet** | docs/exp1-process-model/decision-matrix.xlsx |
| **Diagram sources** | docs/exp1-process-model/excalidraw/ |
| **Team board** | https://github.com/users/SOMASEKAR17/projects/1 |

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
