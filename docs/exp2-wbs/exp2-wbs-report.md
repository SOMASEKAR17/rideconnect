# Experiment 2: Work Breakdown Structure and Estimation

**BCSE301P Software Engineering Lab**

Name: Somasekar Naidu L

Reg. No: 24BCE0912

Project: RideConnect - Peer-to-Peer Campus Ride Sharing

Faculty: Prof Anil Kumar K, SCOPE, VIT Vellore

Lab slot / batch: L15+L16

Date of experiment: 16 December 2026

Repository: https://github.com/SOMASEKAR17/rideconnect

## 1. Experiment Number, Title and Date

Experiment 2 of 10 - Work breakdown structure and estimation. Lab sessions 2 and 3 (2 hours each), 16 December 2026.

## 2. Aim

To decompose my project, RideConnect, into a work breakdown structure (WBS) in four ways (process, product, geographic and role-based), and to estimate effort, duration, staffing and cost, producing a schedule in ProjectLibre.

### 2.1 Expected outcomes

- Build a WBS that follows the 100% rule and ends in work packages.
- View the same project through four different WBS lenses.
- Estimate effort with COCOMO and three-point (PERT) estimation.
- Produce a Gantt chart with dependencies, milestones and a critical path.

## 3. Tools Used

*Table 1. Tools used*

| Tool | Version | Used for |
|---|---|---|
| Excalidraw (excalidraw.com) | Web (Dec 2026) | The four WBS trees |
| Google Sheets | Web (Dec 2026) | WBS tables, dictionary, COCOMO, PERT, schedule and charts |
| ProjectLibre | 1.9.8 | Project plan, Gantt chart, network diagram, critical path, resources |
| Microsoft Word | Microsoft 365 (Version 2411) | This record |
| Git and GitHub (web) | github.com | Repository, commits, tag exp2-final |

## 4. Brief Theory

A work breakdown structure (WBS) splits a project into smaller and smaller pieces until each piece can be estimated, assigned and checked. The lowest level is the work package. The 100% rule says the WBS must contain all of the work in the project and nothing outside it, so every package appears exactly once. The same work can be grouped in different ways: by product feature, by process phase, by place or by role. A WBS dictionary records what each package delivers, who owns it and how it is accepted.

Basic COCOMO estimates effort from size. For an organic project (small, familiar, with flexible requirements), effort E = 2.4 x KLOC^1.05 person-months and duration D = 2.5 x E^0.38 months. PERT estimates each task from an optimistic (O), most likely (M) and pessimistic (P) value: expected time Te = (O + 4M + P) / 6 and standard deviation sigma = (P - O) / 6. The critical path is the longest chain of dependent tasks; its tasks have zero float, so a delay in any of them delays the project. A milestone is a zero-duration point used to check progress.

## 5. Procedure Followed

1. I took the feature sets and user stories US-01 to US-12 from the Experiment 1 backlog as the main deliverables (Section 6.1).
2. I broke them into 22 work packages and arranged them in product, process, geographic and role views (Section 6.2).
3. I checked the 100% rule: each package appears once in every view.
4. I wrote WBS dictionary entries for 10 work packages (Section 6.3).
5. I estimated the size of each module and applied basic COCOMO in organic mode (Section 6.4).
6. I gave each work package O, M and P values and calculated Te and sigma (Section 6.5).
7. I levelled the work for one person from 4 January 2027, using five-day weeks and no holidays (Section 6.6).
8. I worked out the critical path from the logical dependencies and set seven review milestones (Sections 6.7 and 6.8).
9. I opened the plan, with its resource and assignments, in ProjectLibre, checked the resource histogram for overloads, saved the baseline and the .pod file and exported the Gantt chart as PDF (Section 6.9).

Deviations from the manual:

- I drew the WBS trees in Excalidraw instead of draw.io.
- I did the calculations in Google Sheets instead of LibreOffice Calc or Excel.
- This is a solo project, so I own and do all 22 work packages myself.
- I cannot work on two tasks at once, so the schedule runs them one after another, while the critical path is calculated from the logical dependencies only.

## 6. Outputs

### 6.1 Main Deliverables

*Table 2. Deliverables from the Experiment 1 backlog*

| Deliverable (feature set) | User stories | WBS branch |
|---|---|---|
| Accounts and driver verification | US-09 | 2 |
| Ride offers | US-02 | 3 |
| Search and route matching | US-01 | 4 |
| Booking and seats | US-03, US-04 | 5 |
| Payments and fare split | US-05, US-06 | 6 |
| Live trip and SOS | US-07, US-08 | 7 |
| Ratings and notifications | US-10, US-11, US-12 | 8 |
| Project management and design (models for Exp 3-8) | - | 1 |
| Testing and release | - | 9 |

### 6.2 Work Breakdown Structure

The root is the whole project (level 0), level 1 depends on the view and level 2 holds the same 22 work packages.

![Figure 1. Product-based WBS](excalidraw/wbs_product.png)

*Figure 1. Product-based WBS*

![Figure 2. Process-based WBS](excalidraw/wbs_process.png)

*Figure 2. Process-based WBS*

![Figure 3. Geographic WBS](excalidraw/wbs_geographic.png)

*Figure 3. Geographic WBS*

![Figure 4. Role-based WBS](excalidraw/wbs_role.png)

*Figure 4. Role-based WBS*

*Table 3. The same 22 work packages in four WBS views (level 1 of each)*

| WP | Work package | Product | Process | Geographic | Role |
|---|---|---|---|---|---|
| 1.1 | Plan and estimate the project | Project management and design | Project management | Chennai - home (weekends) | Product owner |
| 1.2 | Domain and data model (ERD, schema) | Project management and design | Requirements and modelling | Vellore - campus (weekdays) | Architect |
| 1.3 | UML models (DFD, state, use case, class, sequence) | Project management and design | Requirements and modelling | Chennai - home (weekends) | Architect |
| 2.1 | Sign-up and login with VIT email | Accounts and verification | Implementation | Vellore - campus (weekdays) | Developer |
| 2.2 | Driver licence and vehicle document upload | Accounts and verification | Implementation | Chennai - home (weekends) | Developer |
| 2.3 | Admin verification console | Accounts and verification | Implementation | Vellore - campus (weekdays) | Developer |
| 3.1 | Post, edit and cancel a ride offer | Ride offers | Implementation | Chennai - home (weekends) | Developer |
| 3.2 | Vehicle and seat management | Ride offers | Implementation | Chennai - home (weekends) | Developer |
| 4.1 | Route and detour matching engine (OSM) | Search and matching | Implementation | Vellore - campus (weekdays) | Architect |
| 4.2 | Search screen and filters | Search and matching | Implementation | Chennai - home (weekends) | Developer |
| 5.1 | Seat booking with capacity lock | Booking and seats | Implementation | Vellore - campus (weekdays) | Developer |
| 5.2 | Accept, reject and cancel bookings | Booking and seats | Implementation | Vellore - campus (weekdays) | Developer |
| 6.1 | Fare-split calculator | Payments and fare split | Implementation | Vellore - campus (weekdays) | Developer |
| 6.2 | Payment gateway integration (sandbox) | Payments and fare split | Implementation | Vellore - campus (weekdays) | Developer |
| 6.3 | Refunds and driver payouts | Payments and fare split | Implementation | Vellore - campus (weekdays) | Developer |
| 7.1 | Live location tracking | Live trip and SOS | Implementation | Vellore - campus (weekdays) | Developer |
| 7.2 | SOS alert to campus security | Live trip and SOS | Implementation | Vellore - campus (weekdays) | Developer |
| 8.1 | Ratings and reviews | Ratings and notifications | Implementation | Chennai - home (weekends) | Developer |
| 8.2 | Push, SMS and email notifications | Ratings and notifications | Implementation | Chennai - home (weekends) | Developer |
| 9.1 | Unit and integration tests in CI | Testing and release | Testing | Cloud (GitHub, hosting) | Quality lead |
| 9.2 | Load test of the matcher (JMeter) | Testing and release | Testing | Cloud (GitHub, hosting) | Quality lead |
| 9.3 | Deploy and pilot release | Testing and release | Deployment | Cloud (GitHub, hosting) | Release manager |

### 6.3 WBS Dictionary

The manual asks for at least five entries; the dictionary below has ten.

*Table 4. WBS dictionary*

| ID | Description | Deliverable | Owner | Acceptance criterion |
|---|---|---|---|---|
| 1.1 | Plan and estimate the project: Break down the work, estimate it and plan the schedule | WBS views, COCOMO and PERT sheet, ProjectLibre plan | Somasekar Naidu L | Exp 2 files committed; plan has a baseline and a critical path |
| 2.1 | Sign-up and login with VIT email: Account creation and sign-in restricted to VIT email addresses | Sign-up, login and logout screens and API | Somasekar Naidu L | Only @vitstudent.ac.in / @vit.ac.in addresses can register; tests pass |
| 2.3 | Admin verification console: Review of driver documents by the administrator | Admin page to approve or reject driver documents | Somasekar Naidu L | A driver cannot post an offer until approved; decision is logged |
| 3.1 | Post, edit and cancel a ride offer: Lets a driver publish, change and withdraw a ride offer | Offer form, offer list and cancel action | Somasekar Naidu L | Offer saves route, time and seats; riders are notified on cancel |
| 4.1 | Route and detour matching engine (OSM): Finds offers whose route passes near the pickup and drop points | Matching service using the OpenStreetMap road network | Somasekar Naidu L | Returns drivers within the detour limit in under 2 s for 100 offers |
| 5.1 | Seat booking with capacity lock: Books a seat without overfilling the vehicle | Booking API with a lock on free seats | Somasekar Naidu L | Two riders can never book the last seat at the same time |
| 6.2 | Payment gateway integration (sandbox): Takes the rider share of the fare through the payment gateway | Checkout using the gateway sandbox | Somasekar Naidu L | Successful, failed and cancelled payments are all recorded correctly |
| 7.2 | SOS alert to campus security: Alerts campus security during a trip | SOS button and alert message with live location | Somasekar Naidu L | Alert reaches the security contact within 10 s in a test run |
| 9.1 | Unit and integration tests in CI: Automated checks of the code on every change | Test suite run by GitHub Actions on every pull request | Somasekar Naidu L | All tests pass on main; coverage of core modules at least 60% |
| 9.3 | Deploy and pilot release: Releases the system to the pilot users | Hosted pilot build and release notes | Somasekar Naidu L | Six pilot users complete a full offer-book-pay-rate trip |

### 6.4 Size, COCOMO and Cost

*Table 5. Size estimate*

| Module | Estimated KLOC |
|---|---|
| Accounts and driver verification | 0.6 |
| Ride offers | 0.5 |
| Search and route matching | 1 |
| Booking and seats | 0.6 |
| Payments and fare split | 0.7 |
| Live trip and SOS | 0.7 |
| Ratings and notifications | 0.5 |
| Admin console and reports | 0.4 |
| Total | 5.0 |

Sizes are based on similar student projects (about 500 to 1000 lines per module, backend and UI).

*Table 6. Basic COCOMO (organic mode) and cost*

| Quantity | Formula | Value |
|---|---|---|
| Effort E | 2.4 x KLOC^1.05 | 13.0 person-months |
| Duration D | 2.5 x E^0.38 | 6.6 months |
| Staff | E / D | 1.96 people |
| Cost rate (assumed) | Junior developer stipend | Rs 40,000 per person-month |
| Cost (COCOMO) | E x rate | Rs 520,223 |
| PERT effort (solo schedule) | Sum of Te / 22 | 3.70 person-months |
| Cost (PERT effort) | PERT effort x rate | Rs 147,879 |

COCOMO gives 13.0 person-months against 3.7 from PERT. COCOMO was calibrated on industrial projects and includes work such as formal documentation and coordination, so I use the PERT figure, built from the actual work packages, for the schedule and keep COCOMO as an upper bound.

### 6.5 PERT Estimates

*Table 7. Three-point estimates per work package (days)*

| WP | Work package | O | M | P | Te | Sigma |
|---|---|---|---|---|---|---|
| 1.1 | Plan and estimate the project | 2 | 3 | 5 | 3.17 | 0.50 |
| 1.2 | Domain and data model (ERD, schema) | 2 | 3 | 6 | 3.33 | 0.67 |
| 1.3 | UML models (DFD, state, use case, class, sequence) | 4 | 6 | 10 | 6.33 | 1.00 |
| 2.1 | Sign-up and login with VIT email | 2 | 3 | 5 | 3.17 | 0.50 |
| 2.2 | Driver licence and vehicle document upload | 1 | 2 | 4 | 2.17 | 0.50 |
| 2.3 | Admin verification console | 2 | 3 | 5 | 3.17 | 0.50 |
| 3.1 | Post, edit and cancel a ride offer | 2 | 3 | 5 | 3.17 | 0.50 |
| 3.2 | Vehicle and seat management | 1 | 2 | 3 | 2.00 | 0.33 |
| 4.1 | Route and detour matching engine (OSM) | 4 | 6 | 12 | 6.67 | 1.33 |
| 4.2 | Search screen and filters | 2 | 3 | 5 | 3.17 | 0.50 |
| 5.1 | Seat booking with capacity lock | 3 | 4 | 8 | 4.50 | 0.83 |
| 5.2 | Accept, reject and cancel bookings | 2 | 3 | 5 | 3.17 | 0.50 |
| 6.1 | Fare-split calculator | 1 | 2 | 3 | 2.00 | 0.33 |
| 6.2 | Payment gateway integration (sandbox) | 3 | 5 | 10 | 5.50 | 1.17 |
| 6.3 | Refunds and driver payouts | 2 | 3 | 6 | 3.33 | 0.67 |
| 7.1 | Live location tracking | 3 | 5 | 9 | 5.33 | 1.00 |
| 7.2 | SOS alert to campus security | 2 | 3 | 6 | 3.33 | 0.67 |
| 8.1 | Ratings and reviews | 2 | 3 | 4 | 3.00 | 0.33 |
| 8.2 | Push, SMS and email notifications | 2 | 3 | 5 | 3.17 | 0.50 |
| 9.1 | Unit and integration tests in CI | 3 | 5 | 8 | 5.17 | 0.83 |
| 9.2 | Load test of the matcher (JMeter) | 2 | 3 | 6 | 3.33 | 0.67 |
| 9.3 | Deploy and pilot release | 2 | 3 | 5 | 3.17 | 0.50 |

Total for one person working in sequence: 81.3 working days. Project sigma = square root of the sum of sigma squared = 3.3 days.

### 6.6 Schedule

*Table 8. Levelled schedule for one person*

| WP | Work package | Start | Finish | Predecessors |
|---|---|---|---|---|
| 1.1 | Plan and estimate the project | 4 Jan 2027 | 7 Jan 2027 | - |
| 1.2 | Domain and data model (ERD, schema) | 7 Jan 2027 | 12 Jan 2027 | 1.1 |
| 1.3 | UML models (DFD, state, use case, class, sequence) | 12 Jan 2027 | 20 Jan 2027 | 1.2 |
| 2.1 | Sign-up and login with VIT email | 20 Jan 2027 | 25 Jan 2027 | 1.2 |
| 2.2 | Driver licence and vehicle document upload | 26 Jan 2027 | 28 Jan 2027 | 2.1 |
| 2.3 | Admin verification console | 28 Jan 2027 | 2 Feb 2027 | 2.2 |
| 3.1 | Post, edit and cancel a ride offer | 2 Feb 2027 | 5 Feb 2027 | 2.1 |
| 3.2 | Vehicle and seat management | 5 Feb 2027 | 9 Feb 2027 | 3.1 |
| 4.1 | Route and detour matching engine (OSM) | 9 Feb 2027 | 18 Feb 2027 | 3.1 |
| 4.2 | Search screen and filters | 18 Feb 2027 | 23 Feb 2027 | 4.1 |
| 5.1 | Seat booking with capacity lock | 23 Feb 2027 | 1 Mar 2027 | 4.2, 3.2 |
| 5.2 | Accept, reject and cancel bookings | 1 Mar 2027 | 4 Mar 2027 | 5.1 |
| 6.1 | Fare-split calculator | 5 Mar 2027 | 8 Mar 2027 | 5.1 |
| 6.2 | Payment gateway integration (sandbox) | 9 Mar 2027 | 16 Mar 2027 | 6.1 |
| 6.3 | Refunds and driver payouts | 16 Mar 2027 | 19 Mar 2027 | 6.2 |
| 7.1 | Live location tracking | 19 Mar 2027 | 29 Mar 2027 | 5.2 |
| 7.2 | SOS alert to campus security | 29 Mar 2027 | 1 Apr 2027 | 7.1 |
| 8.1 | Ratings and reviews | 1 Apr 2027 | 6 Apr 2027 | 5.2 |
| 8.2 | Push, SMS and email notifications | 6 Apr 2027 | 9 Apr 2027 | 5.2 |
| 9.1 | Unit and integration tests in CI | 9 Apr 2027 | 16 Apr 2027 | 6.3, 7.2, 8.1, 8.2, 2.3 |
| 9.2 | Load test of the matcher (JMeter) | 16 Apr 2027 | 22 Apr 2027 | 9.1 |
| 9.3 | Deploy and pilot release | 22 Apr 2027 | 27 Apr 2027 | 9.2 |

The project starts on 4 January 2027 and is planned to finish on 27 Apr 2027.

### 6.7 Critical Path

*Table 9. Logical network with no resource limit (days)*

| WP | Te | ES | EF | LS | LF | Float |
|---|---|---|---|---|---|---|
| 1.1 | 3.2 | 0.0 | 3.2 | 0.0 | 3.2 | 0.0 |
| 1.2 | 3.3 | 3.2 | 6.5 | 3.2 | 6.5 | 0.0 |
| 1.3 | 6.3 | 6.5 | 12.8 | 44.3 | 50.7 | 37.8 |
| 2.1 | 3.2 | 6.5 | 9.7 | 6.5 | 9.7 | 0.0 |
| 2.2 | 2.2 | 9.7 | 11.8 | 33.7 | 35.8 | 24.0 |
| 2.3 | 3.2 | 11.8 | 15.0 | 35.8 | 39.0 | 24.0 |
| 3.1 | 3.2 | 9.7 | 12.8 | 9.7 | 12.8 | 0.0 |
| 3.2 | 2.0 | 12.8 | 14.8 | 20.7 | 22.7 | 7.8 |
| 4.1 | 6.7 | 12.8 | 19.5 | 12.8 | 19.5 | 0.0 |
| 4.2 | 3.2 | 19.5 | 22.7 | 19.5 | 22.7 | 0.0 |
| 5.1 | 4.5 | 22.7 | 27.2 | 22.7 | 27.2 | 0.0 |
| 5.2 | 3.2 | 27.2 | 30.3 | 27.2 | 30.3 | 0.0 |
| 6.1 | 2.0 | 27.2 | 29.2 | 28.2 | 30.2 | 1.0 |
| 6.2 | 5.5 | 29.2 | 34.7 | 30.2 | 35.7 | 1.0 |
| 6.3 | 3.3 | 34.7 | 38.0 | 35.7 | 39.0 | 1.0 |
| 7.1 | 5.3 | 30.3 | 35.7 | 30.3 | 35.7 | 0.0 |
| 7.2 | 3.3 | 35.7 | 39.0 | 35.7 | 39.0 | 0.0 |
| 8.1 | 3.0 | 30.3 | 33.3 | 36.0 | 39.0 | 5.7 |
| 8.2 | 3.2 | 30.3 | 33.5 | 35.8 | 39.0 | 5.5 |
| 9.1 | 5.2 | 39.0 | 44.2 | 39.0 | 44.2 | 0.0 |
| 9.2 | 3.3 | 44.2 | 47.5 | 44.2 | 47.5 | 0.0 |
| 9.3 | 3.2 | 47.5 | 50.7 | 47.5 | 50.7 | 0.0 |

Critical path: 1.1 > 1.2 > 2.1 > 3.1 > 4.1 > 4.2 > 5.1 > 5.2 > 7.1 > 7.2 > 9.1 > 9.2 > 9.3. Its length is 50.7 working days. This is shorter than the 81.3-day solo schedule because the network assumes independent branches can run in parallel.

### 6.8 Milestones

*Table 10. Sprint review milestones (duration 0)*

| ID | Milestone | After WP | Date |
|---|---|---|---|
| M0 | Iteration 0 review - models and plan | 1.3 | 20 Jan 2027 |
| M1 | Iteration 1 review - accounts and offers | 3.2 | 9 Feb 2027 |
| M2 | Iteration 2 review - matching and booking | 5.2 | 4 Mar 2027 |
| M3 | Iteration 3 review - payments | 6.3 | 19 Mar 2027 |
| M4 | Iteration 4 review - live trip and SOS | 7.2 | 1 Apr 2027 |
| M5 | Iteration 5 review - ratings and notifications | 8.2 | 9 Apr 2027 |
| M6 | Release review - pilot launch | 9.3 | 27 Apr 2027 |

### 6.9 ProjectLibre Plan and Resources

The plan is saved as rideconnect-exp2.pod with a baseline. Its tasks are linked finish-to-start, and the Gantt chart is exported as rideconnect-exp2-gantt.pdf. The resource histogram stays within 100%, so there are no overloads.

*Table 11. Resources and assignments*

| Resource | Type | Rate | Assigned to |
|---|---|---|---|
| Somasekar Naidu L | Work, 100% | Rs 40,000 per month (about Rs 227 per hour) | All 22 work packages |
| Pilot users (6 classmates) | Work, not costed | - | Demo at each sprint review; 9.3 pilot release |

![Figure 5. Gantt chart with baseline, Iterations 0 to 3](screenshots/p01_gantt_1.jpg)

*Figure 5. Gantt chart with baseline, Iterations 0 to 3*

![Figure 6. Gantt chart, later iterations and review milestones](screenshots/p02_gantt_2.jpg)

*Figure 6. Gantt chart, later iterations and review milestones*

![Figure 7. Network diagram (first part of the chain)](screenshots/p03_network.jpg)

*Figure 7. Network diagram (first part of the chain)*

![Figure 8. Resource histogram for the developer](screenshots/p04_histogram.jpg)

*Figure 8. Resource histogram for the developer*

ProjectLibre marks the tasks in red as critical. The levelled plan runs them one after another, so it shows more critical tasks than the logical network in Section 6.7.

### 6.10 Repository and Project Board

![Figure 9. Experiment 2 folder in the GitHub repository](screenshots/g01_exp2_folder.jpg)

*Figure 9. Experiment 2 folder in the GitHub repository*

![Figure 10. Commit history of docs/exp2-wbs](screenshots/g02_commits.jpg)

*Figure 10. Commit history of docs/exp2-wbs*

![Figure 11. Project board with the user stories from Experiment 1; US-02 and US-09 are Ready for Iteration 1](screenshots/g03_board.jpg)

*Figure 11. Project board with the user stories from Experiment 1; US-02 and US-09 are Ready for Iteration 1*

## 7. Consistency Check Against Earlier Experiments

- All user stories US-01 to US-12 from Experiment 1 map to a WBS branch.
- US-09 (verification) and US-02 (ride offers), planned for Iteration 1 on the Experiment 1 board, are the Iteration 1 work here.
- Surge pricing, commercial drivers and insurance claims stay out of scope.
- Experiment 1 set 2-week (10 working day) iterations. The solo schedule gives these lengths in working days: M0 12.8, M1 13.7, M2 17.5, M3 10.8, M4 8.7, M5 6.2, M6 11.7. Where an iteration is longer than 10 days, I will have to cut its scope or revise the iteration plan.

## 8. Result

I broke RideConnect down into 22 work packages and showed them in four WBS views. The size is 5.0 KLOC, giving a COCOMO effort of 13.0 person-months. The PERT total is 81.3 working days (sigma 3.3 days), and the planned finish is 27 Apr 2027 from a 4 January 2027 start. I also identified the critical path and set seven review milestones.

## 9. Repository Link and Tag

Repository: https://github.com/SOMASEKAR17/rideconnect

Tag for this experiment: exp2-final

Report (Markdown): docs/exp2-wbs/exp2-wbs-report.md

Report (Word): docs/exp2-wbs/exp2-wbs-report.docx

Tables and charts (Google Sheets copy): docs/exp2-wbs/rideconnect-exp2-tables.xlsx

WBS trees: docs/exp2-wbs/excalidraw/

Project plan: docs/exp2-wbs/rideconnect-exp2.pod (also rideconnect-exp2-plan.xml)

Gantt chart: docs/exp2-wbs/rideconnect-exp2-gantt.pdf

Screenshots: docs/exp2-wbs/screenshots/

## 10. AI-Use Declaration

AI tools were used for some parts of this document.

## Appendix A. Viva Preparation

**Q1. State the 100% rule. Why does it matter?**

The children of every node together cover all of its work, and nothing more. It stops work being missed or counted twice, so the estimate covers the real scope.

**Q2. What makes a good work package?**

It has one owner, a clear deliverable and acceptance criterion, and can be estimated and finished in roughly 8 to 80 hours.

**Q3. When would a geographic WBS be more useful than a product WBS?**

When teams are in different places or offshore and the work has to be handed out, coordinated and costed by location.

**Q4. What are the three modes of COCOMO and how do they differ?**

Organic is for small teams on familiar problems, semi-detached for medium projects with mixed experience, and embedded for tightly constrained systems. Effort rises from organic to embedded: E = 2.4 KLOC^1.05, 3.0 KLOC^1.12 and 3.6 KLOC^1.20.

**Q5. Why does PERT weight the most likely value by 4?**

It approximates a beta distribution: the usual case dominates, while the optimistic and pessimistic values still pull the estimate.

**Q6. What is the critical path, and what happens if a task on it slips?**

It is the longest chain of dependent tasks and has zero float. If a task on it slips, the project finish slips by the same amount.

**Q7. What is the difference between effort and duration?**

Effort is the amount of work, in person-days or person-months. Duration is the calendar time taken, which depends on how many people work and on the dependencies.
