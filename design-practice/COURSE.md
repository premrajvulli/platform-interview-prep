# Daily practice cards

Read one card and try the problem before opening the check. All traffic, prices and workload targets are fictional exercises. For the guided version run `python3 study.py`.

## Week 1 · Short links · Follow a request

### Day 01

**Request flow** · HLD

A request asks a service to do something. Its response tells the caller what happened. A redirect tells a browser where to go next.

**Try it** A visitor opens /abc. It points to https://example.org/learn. Draw who looks up abc, who returns the address and who fetches the page. Repeat for /missing.

**Interview** If the destination is down, can the redirect still succeed?

<details>
<summary>Check after your attempt</summary>

The service looks up the code and returns 302 with a Location header for a match. The browser makes the second request. A missing code gets 404. Compare guide/first-request.md after trying.

</details>

### Day 02

**Requirements** · Both

A feature says what users can do. A quality target says how well it must work under stated conditions.

**Try it** For a short-link service write two user actions, one measurable speed target and one feature to defer.

**Interview** Whose time does your target exclude?

<details>
<summary>Check after your attempt</summary>

Example target for practice only — 95% of lookups complete within 100 ms at 200 requests per second, measured at the service. Defer click reports.

</details>

### Day 03

**API contract** · HLD

An API contract lets two programs agree on an input, a result and errors.

**Try it** Write a create-link request and response. Include one example with no destination and one where the desired code is taken.

**Interview** How can a client distinguish a bad address from a taken name?

<details>
<summary>Check after your attempt</summary>

Try POST /links with code and url. Return 201 on creation, 400 on missing input and 409 on a code conflict. Include a sample response body.

</details>

### Day 04

**Data model** · Both

A record groups related fields. A key identifies one record. A database uniqueness rule can prevent duplicate keys.

**Try it** Sketch two link rows. Can two codes point to the same destination? Can one code point to two destinations at once? Write the rule in SQL or words.

**Interview** What happens when two clients request the same code simultaneously?

<details>
<summary>Check after your attempt</summary>

Use code as primary key and destination as required. A unique constraint on destination would reject two aliases for one page.

</details>

### Day 05

**Function contract** · LLD

A function contract describes inputs, outputs and the meaning of failure, independent of storage.

**Try it** Write resolve(code, links) in Python. Predict a result for abc and for missing. Run both. Compare labs/links.py.

**Interview** Why keep HTTP status codes outside the lookup function?

<details>
<summary>Check after your attempt</summary>

A dictionary maps short names to addresses. Returning None for an unknown code lets another function choose the HTTP response.

</details>

### Day 06

**Boundary tests** · LLD

A boundary test checks precisely where a rule changes from true to false.

**Try it** Make a link expire at time 60. Predict and test results at 59, 60 and 61. Pass time as an argument.

**Interview** What should happen if no expiry is configured?

<details>
<summary>Check after your attempt</summary>

Choose and document a rule. With now >= expires_at the last two lookups fail. An explicit clock keeps tests repeatable. See labs/expiry.py.

</details>

### Day 07

**First design walkthrough** · Both

A walkthrough connects a user action to a stored record and a piece of code.

**Try it** In 10 minutes draw create and open paths from memory. Zoom into resolve and give one test. Record your weakest point.

**Interview** Why start with one service and one database?

<details>
<summary>Check after your attempt</summary>

Label arrows with actions. Include who owns code uniqueness, the missing case and one feature you left out.

</details>

## Week 2 · Short links · Design the code

### Day 08

**Encapsulation** · LLD

An object can protect a rule by controlling how its data is changed.

**Try it** Create a Link object that refuses an empty code and exposes is_active(now). Write one invalid example.

**Interview** What invalid state can a caller still create?

<details>
<summary>Check after your attempt</summary>

Use a frozen Python dataclass with validation in __post_init__ or a small class with a constructor. Test an empty string.

</details>

### Day 09

**Single responsibility** · LLD

Code that changes for different reasons can live in separate functions.

**Try it** Separate URL validation, lookup and HTTP response building. Show which code would change for a command-line client.

**Interview** What would you keep together in a tiny project?

<details>
<summary>Check after your attempt</summary>

Keep the lookup usable without a web server. A command-line client can print an address while the web handler sends a redirect.

</details>

### Day 10

**Interface** · LLD

An interface names the operations that callers can rely on. It can be as small as one method.

**Try it** Define a LinkStore with get(code). Write an in-memory implementation and a test that retrieves a missing link.

**Interview** How would you replace dictionary storage with SQL?

<details>
<summary>Check after your attempt</summary>

Specify whether get returns None or raises on absence. Define a different outcome for storage failure.

</details>

### Day 11

**Dependency injection** · LLD

A caller can supply a dependency so the code using it does not need to construct it.

**Try it** Give a resolver a store through its constructor. Pass a fake store that raises TimeoutError. Test the result.

**Interview** How does this help test rare failures?

<details>
<summary>Check after your attempt</summary>

Keep missing and unavailable separate. The handler can map the latter to 503. Confirm a timeout cannot become a cached 404.

</details>

### Day 12

**Strategy pattern** · LLD

A strategy is a replaceable algorithm behind a stable call.

**Try it** Let a creator take a code generator. Test with a predictable sequence that yields a taken code then a free code.

**Interview** When is a function enough instead of a class hierarchy?

<details>
<summary>Check after your attempt</summary>

In Python the generator can be a callable. Let the store enforce uniqueness and put a limit on attempts.

</details>

### Day 13

**Collision handling** · LLD

Two attempts can produce the same identifier. Only an atomic claim can determine the winner safely across writers.

**Try it** Write pseudocode for up to three insert attempts. Test three collisions and verify the existing record survives.

**Interview** Why is checking availability before inserting insufficient?

<details>
<summary>Check after your attempt</summary>

Try the insert directly. Retry only on a generated-code conflict. For a user-selected alias, return a conflict without silently changing it.

</details>

### Day 14

**Change request** · LLD

A design is easier to evaluate when you change a requirement and count what must move.

**Try it** Add a disabled flag. Show the changed code, one test for a disabled link and one for an active link. Explain in two minutes.

**Interview** What part of the design did you simplify after this change?

<details>
<summary>Check after your attempt</summary>

Keep the active rule in one place. Note any cached copies that might still redirect after disabling.

</details>

## Week 3 · Short links · Scale only when needed

### Day 15

**Request rate** · HLD

Requests per second measure traffic. A daily average can hide bursts.

**Try it** Assume 8.64 million redirects and 86,400 creates per day. Calculate average rates, read-to-write ratio and a 10× peak.

**Interview** How would a campaign change your peak assumption?

<details>
<summary>Check after your attempt</summary>

Divide by 86,400 seconds. Averages are 100 and 1 per second. The ratio is 100 to 1. Assumed peaks are 1,000 and 10 per second.

</details>

### Day 16

**Storage estimate** · HLD

A capacity estimate multiplies record size by count and retention. Count indexes and copies separately.

**Try it** At 100,000 new links per day and 500 bytes per row, estimate one year of raw storage and three total copies.

**Interview** Which input would you measure before budgeting?

<details>
<summary>Check after your attempt</summary>

50 MB per day, 18.25 GB per 365 days and 54.75 GB for three copies in decimal units. Excludes indexes, overhead and backups.

</details>

### Day 17

**Latency percentiles** · HLD

A percentile describes a position in sorted measurements. Slow requests can hide behind a fast median.

**Try it** Sort 18 requests of 20 ms, one of 80 ms and one of 900 ms. Compute nearest-rank p50, p95 and p99.

**Interview** Which requests would you inspect first and why?

<details>
<summary>Check after your attempt</summary>

Use rank ceil(p × 20) counting from 1. Ranks 10, 19 and 20 give 20, 80 and 900 ms. A sample of 20 is too small for a stable p99.

</details>

### Day 18

**Index choice** · Both

An index is an extra lookup structure. It takes storage and work on writes.

**Try it** Design indexes for looking up a code and listing an owner’s latest 20 links. Write the two query shapes.

**Interview** When might a scan cost less than using the index?

<details>
<summary>Check after your attempt</summary>

A primary key handles code. For an owner filter and time order consider (owner_id, created_at DESC, code). Verify with a query plan and realistic data.

</details>

### Day 19

**Horizontal scaling** · HLD

A load balancer routes requests across copies of a service. State held by one copy can be invisible to others.

**Try it** Draw two app instances. Create on A, read on B and then stop A. Mark where shared state must live.

**Interview** Which dependency still has a single point of failure?

<details>
<summary>Check after your attempt</summary>

Keep committed links in shared durable storage. Route traffic to healthy instances. Adding app instances can increase database connections.

</details>

### Day 20

**Cache-aside** · Both

Look in a fast temporary store first. On a miss, load from the source and fill the cache.

**Try it** Trace two reads for abc. At 1,000 reads per second and a measured 90% hit rate, estimate database reads. Add a disable operation.

**Interview** What would change if revocation had to be immediate?

<details>
<summary>Check after your attempt</summary>

About 100 reads per second reach storage in steady state. Invalidation plus a short expiry limits stale reads, but consider concurrent refills.

</details>

### Day 21

**Scale review** · HLD

A change is easier to justify when a measurement tells you when to make it.

**Try it** Present a simple version and a busier version of the shortener. Draw both. Pick one upgrade and a measurable trigger.

**Interview** One code receives 80% of traffic. Which upgrade helps most?

<details>
<summary>Check after your attempt</summary>

Compare app saturation with database saturation. Size a test, define success and remove the extra component if it does not help.

</details>

## Week 4 · Seat booking · Keep promises under concurrency

### Day 22

**Invariant** · LLD

An invariant is a rule that must remain true after every valid operation.

**Try it** Two fans try to book A1 at the same show. Write a rule for confirmations and a counterexample for different shows.

**Interview** Where is the last line of enforcement?

<details>
<summary>Check after your attempt</summary>

At most one active confirmed booking per (show, seat). Different shows may reuse A1. Include cancelled bookings in your model.

</details>

### Day 23

**State machine** · LLD

A state machine lists allowed changes and rejects all others.

**Try it** Draw AVAILABLE, HELD and BOOKED for one seat. Add owner and expiry guards. Write one invalid transition.

**Interview** Can a late payment confirm a seat already held by another buyer?

<details>
<summary>Check after your attempt</summary>

A valid hold can be confirmed only by its owner before expiry. An expired hold can release the seat. Test confirmation at the expiry instant.

</details>

### Day 24

**Transaction** · Both

A transaction groups database changes that should commit together or roll back together.

**Try it** A local booking updates a seat and writes a booking row. Simulate a crash in between. Write the transaction boundary.

**Interview** What problem remains if both transactions read AVAILABLE first?

<details>
<summary>Check after your attempt</summary>

Use one database transaction and a guarded update. Roll back if the seat was unavailable or the booking insert failed. Keep a slow external payment outside it.

</details>

### Day 25

**Optimistic concurrency** · LLD

A version check lets a writer change a record only if the version it read is still current.

**Try it** Two clients read version 7. Write a conditional update and predict each row count. Try labs/seat.py.

**Interview** When do frequent retries become expensive?

<details>
<summary>Check after your attempt</summary>

Update only an available seat at version 7 and increment its version. One writer changes one row. The other sees zero and must handle the conflict.

</details>

### Day 26

**Pessimistic locking** · Both

A lock makes a competing writer wait while a short critical decision is made.

**Try it** Compare a row lock with version checks for a flash sale. Show a safe order for locking A1 and A2.

**Interview** What should a buyer see on lock timeout?

<details>
<summary>Check after your attempt</summary>

Acquire rows in stable order, recheck state and commit quickly. A common order reduces deadlock risk. Never wait on user input while holding locks.

</details>

### Day 27

**Idempotency** · Both

An idempotent operation can be repeated without adding another effect for the same logical request.

**Try it** A booking succeeds but the reply is lost. Sketch a request-key table and handle a retry with a different seat under the same key.

**Interview** How long must the original response remain available?

<details>
<summary>Check after your attempt</summary>

Scope the key to the caller and operation. Persist a request fingerprint and result atomically with the local change. Reject conflicting reuse and define in-progress behavior.

</details>

### Day 28

**Booking interview** · Both

A failure timeline exposes unsafe assumptions about who owns a seat.

**Try it** In 25 minutes design booking for a popular show. Act out concurrent holds, expiry, late payment and a repeated callback.

**Interview** What evidence proves one seat cannot be sold twice?

<details>
<summary>Check after your attempt</summary>

Show the invariant, conditional write, durable booking state and a recovery path such as refund or reconciliation for late payment.

</details>

## Week 5 · Notifications · Work that finishes later

### Day 29

**Queue** · HLD

A queue stores work until a worker can process it. Acceptance and completion become different events.

**Try it** Send a booking email when the provider takes 8 seconds. Draw the response and delivery paths. Name the durable acceptance point.

**Interview** How does a customer know whether an email was delivered?

<details>
<summary>Check after your attempt</summary>

Store a durable notification request before promising acceptance. Return a job ID and expose a status. A worker calls the provider later.

</details>

### Day 30

**Delivery semantics** · Both

With at-least-once delivery a worker may receive the same message again.

**Try it** The worker sends an email and crashes before acknowledging the message. Draw what happens on restart.

**Interview** What can you promise without provider support?

<details>
<summary>Check after your attempt</summary>

A local sent flag alone leaves a crash window. Use a stable provider idempotency key where supported. Otherwise document duplicates and reconcile uncertain sends.

</details>

### Day 31

**Transactional outbox** · HLD

An outbox records the intent to publish an event in the same transaction as a business change.

**Try it** A booking commits while the broker is down. Sketch an outbox row and a relay that resumes later.

**Interview** What metric tells you the relay is stuck?

<details>
<summary>Check after your attempt</summary>

Write an event ID and body beside the booking. A relay publishes pending rows and marks success. A crash after publish may cause a duplicate.

</details>

### Day 32

**Retry policy** · LLD

Backoff spaces repeat attempts. Jitter varies the delay to keep many clients from retrying together.

**Try it** Draft a retry schedule for timeouts and temporary provider errors. Include one invalid address and a maximum age.

**Interview** If three layers each try three times, how many calls could reach the provider?

<details>
<summary>Check after your attempt</summary>

Retry only eligible failures with bounded randomized waits and an overall deadline. Respect provider retry instructions. Avoid repeated side effects.

</details>

### Day 33

**Dead-letter handling** · HLD

A dead-letter queue holds failed work separately so operators can inspect and recover it.

**Try it** A malformed email job fails repeatedly. Define when to isolate it, who gets alerted and a safe replay checklist.

**Interview** How would you prevent replaying an obsolete cancellation email?

<details>
<summary>Check after your attempt</summary>

Include event ID, reason and attempt count. Correct the cause, verify eligibility, replay a small batch and monitor duplicates.

</details>

### Day 34

**Event ordering** · Both

Ordering may matter for one entity even if unrelated entities can make progress independently.

**Try it** Booking version 3 cancels a seat. Version 2 confirms it and arrives late. Write a consumer rule for full snapshots.

**Interview** What changes if each message contains only a change?

<details>
<summary>Check after your attempt</summary>

Track the newest applied version per booking with an atomic update. Ignore older snapshots. Deltas may require missing events to be recovered first.

</details>

### Day 35

**Notification interview** · Both

A status model makes the limits of asynchronous delivery visible.

**Try it** Design email and SMS for 100 bookings per second. Draw the outbox and workers and write a send(channel, message) contract.

**Interview** How would an SMS outage affect email?

<details>
<summary>Check after your attempt</summary>

Separate queued, provider accepted, delivered if confirmed, and failed. Give each channel an independent retry budget and deduplication key.

</details>

## Week 6 · API limits · Control load fairly

### Day 36

**Fixed window** · LLD

A fixed window counts events inside each clock interval and resets at the next boundary.

**Try it** Allow 3 requests per minute. Write a function and test three at second 59 followed by three at 60.

**Interview** How would a strict rolling minute change the answer?

<details>
<summary>Check after your attempt</summary>

Use integer division by 60 for the window. All six can pass in two seconds. State whether that violates the product requirement.

</details>

### Day 37

**Sliding window** · LLD

A sliding window counts only recent events relative to the current request.

**Try it** Use a queue of accepted timestamps. For a 60-second window test 0, 1, 2, 59 and 60 with limit 3.

**Interview** What memory cost comes with tracking individual requests?

<details>
<summary>Check after your attempt</summary>

For (now−60, now], remove times at or before now−60. Allow the first three, reject 59 and allow 60. Assume ordered input.

</details>

### Day 38

**Token bucket** · LLD

A bucket gains tokens over time up to a cap. Each allowed request spends a token.

**Try it** Start full with capacity 3 and refill 1 per second. Trace four attempts at 0 and two at 2. Implement and test.

**Interview** Why inject time instead of sleeping in tests?

<details>
<summary>Check after your attempt</summary>

Use min(capacity, previous + elapsed × rate) before spending. Expect three successes then one rejection, then two successes. Compare labs/bucket.py.

</details>

### Day 39

**Atomic update** · Both

A read, decision and write must act as a single operation if two workers can spend the same token.

**Try it** Show the race when two workers both read one remaining token. Mark the section that must run atomically.

**Interview** How do multiple app instances coordinate?

<details>
<summary>Check after your attempt</summary>

Put refill, check and decrement behind one shared atomic operation. A local lock covers only callers sharing that lock.

</details>

### Day 40

**Partition key** · HLD

A partition key decides which machine owns a group of records.

**Try it** Spread limits for 10,000 tenants over four workers. One tenant produces half the traffic. Draw where the hot key lands.

**Interview** Would you trade accuracy for lower latency?

<details>
<summary>Check after your attempt</summary>

Hashing tenant IDs spreads many keys, but a single very busy tenant still has one owner. Splitting its quota requires coordination or bounded error.

</details>

### Day 41

**Failure policy** · HLD

When a dependency fails, you must decide which requests can safely proceed.

**Try it** The counter store is down. Decide what happens to public reads and expensive AI jobs. Give a fallback and an alert for each.

**Interview** Which customer promise or cost constraint drives the choice?

<details>
<summary>Check after your attempt</summary>

Consider a bounded local fallback for reads and a conservative refusal for high-cost jobs. Local limits can multiply with replica count.

</details>

### Day 42

**Rate limiter interview** · Both

A complete design connects the externally visible limit to a concrete algorithm.

**Try it** Design a per-tenant API limiter for three app instances. Draw the decision path and write the atomic function contract.

**Interview** How would you prove a single busy tenant cannot starve the rest?

<details>
<summary>Check after your attempt</summary>

State burst capacity, refill, key scope, clock source and fallback. Explain a 429 response and how a caller can retry.

</details>

## Week 7 · Reliability · Run a service

### Day 43

**Service-level objective** · HLD

An indicator is something you measure. An objective is the target over a time window. The allowed misses form an error budget.

**Try it** Define a good redirect. For 2 million eligible requests in 30 days and 99.9% success, compute the allowed misses.

**Interview** Why might server uptime hide a bad customer experience?

<details>
<summary>Check after your attempt</summary>

2,000 requests may fail the target. Define whether correct 404s, timeouts and slow responses count. Use the same denominator for the dashboard.

</details>

### Day 44

**Timeout budget** · Both

A deadline caps total waiting. Each downstream call must fit inside the remaining time.

**Try it** Allocate 500 ms to two sequential dependencies, application work and a margin. Decide whether a retry fits after 400 ms.

**Interview** What if an upstream caller has a shorter deadline?

<details>
<summary>Check after your attempt</summary>

One split is 150 + 200 + 100 + 50 ms. Only 100 ms remains after 400. Reserve time to return a response and cancel work where possible.

</details>

### Day 45

**Circuit breaker** · LLD

A circuit breaker pauses calls to a struggling dependency, then allows a limited probe.

**Try it** Draw closed, open and half-open states for a reporting API. Test one failed probe and one successful probe.

**Interview** How do you avoid hiding an outage behind fallback data?

<details>
<summary>Check after your attempt</summary>

Specify a failure threshold, a cooldown and a limit on concurrent probes. Failed probes reopen the circuit. Test with simulated time.

</details>

### Day 46

**Bulkhead** · HLD

Separate resource pools can contain one workload’s failures.

**Try it** Large exports consume all 40 database connections and block interactive queries. Allocate a budget and a queue limit.

**Interview** What capacity might remain idle because of isolation?

<details>
<summary>Check after your attempt</summary>

Example starting point — 28 interactive, 8 export and 4 reserved across the whole service. Test utilization and account for all replicas.

</details>

### Day 47

**Observability** · Both

Metrics summarize behavior, traces connect one request across calls and logs record events.

**Try it** A redirect p95 doubles. Sketch three measurements and a trace that can distinguish slow storage from cache misses.

**Interview** Which symptom should wake the on-call engineer?

<details>
<summary>Check after your attempt</summary>

Compare cache hit rate, lookup duration and database wait time. Use a trace ID to find an example. Keep per-user IDs out of metric labels.

</details>

### Day 48

**Recovery objectives** · HLD

RTO is a target for time to restore service. RPO is a target for how much recent data may be lost.

**Try it** A database fails at 12:00. RTO is 30 minutes and RPO is 5 minutes. The last usable backup is 11:45. Evaluate the gap.

**Interview** What evidence would you require before claiming the targets are met?

<details>
<summary>Check after your attempt</summary>

Restore by 12:30 with data through at least 11:55. The backup alone misses RPO by 10 minutes. Plan a restore drill with recoverable logs.

</details>

### Day 49

**Incident review** · Both

An incident review connects an observed symptom to a change that reduces recurrence.

**Try it** A cache outage sends 10× normal traffic to storage. Walk through detection, containment, recovery and one prevention test.

**Interview** How could retrying every request make recovery slower?

<details>
<summary>Check after your attempt</summary>

Estimate storage headroom. Bound concurrency, shed optional work and warm the cache gradually. State who can restore normal traffic and when.

</details>

## Week 8 · Parking garage · Object design interview

### Day 50

**Domain model** · LLD

An entity has a lasting identity. A value object is defined by its contents.

**Try it** Model a garage with bays, tickets, vehicles and a money amount. Show two objects that can be equal without being the same entity.

**Interview** Which detail would you omit for a single-level garage?

<details>
<summary>Check after your attempt</summary>

Give a bay and ticket stable IDs. Equal amounts with the same currency can be interchangeable. List which object owns occupancy.

</details>

### Day 51

**Composition** · LLD

Composition builds behavior by combining smaller objects.

**Try it** Electric and accessible bays can overlap. Represent both features without a subclass for every combination.

**Interview** When would a subtype with its own behavior help?

<details>
<summary>Check after your attempt</summary>

Use a set of supported features and check that requested features are a subset. Add a new feature in one test.

</details>

### Day 52

**Allocation policy** · LLD

Separate a choice of candidate from the operation that reserves it.

**Try it** Implement nearest_eligible(bays, needs). Handle equal distances and no suitable bay.

**Interview** What changes when two entrances allocate simultaneously?

<details>
<summary>Check after your attempt</summary>

Filter for available, matching bays. Break ties by stable ID. Recheck availability when claiming the chosen bay.

</details>

### Day 53

**Pricing rules** · LLD

A pure function computes a result from its inputs and has no external effects.

**Try it** Charge ₹30 per started hour after a 10-minute free allowance. Bill only the excess. Test 10, 11, 70 and 71 minutes.

**Interview** How would you introduce a daily maximum without changing the ticket?

<details>
<summary>Check after your attempt</summary>

The expected fees are ₹0, ₹30, ₹30 and ₹60. Round positive excess up to whole hours. Decide how negative durations fail.

</details>

### Day 54

**Lifecycle ownership** · LLD

One operation should coordinate changes that must stay consistent.

**Try it** Closing a paid ticket frees its bay. Sketch the method, guard conditions and duplicate-exit behavior.

**Interview** Which object can prevent an unpaid exit?

<details>
<summary>Check after your attempt</summary>

Persist ticket closure and bay release together. Check the current ticket ID so a repeated old exit cannot release a reassigned bay.

</details>

### Day 55

**Test doubles** · LLD

A test double replaces a collaborator with a predictable stand-in.

**Try it** Use a fake payment gateway and simulate approved, declined and timeout responses. Assert ticket and bay state for each.

**Interview** Which integration failure would a fake miss?

<details>
<summary>Check after your attempt</summary>

For an uncertain outcome keep a pending state. Reconcile by payment ID before attempting another charge. Keep real payment calls out of unit tests.

</details>

### Day 56

**Garage coding interview** · LLD

A working vertical slice connects one user action to its state changes and tests.

**Try it** In 35 minutes implement entry and exit for two bays. Test full garage, duplicate exit and an ordinary visit. Sketch concurrent entry separately.

**Interview** How would you add a second pricing model in five minutes?

<details>
<summary>Check after your attempt</summary>

Start with method signatures and rules. Run the smallest case early. Explain exactly which rules your single-process code leaves unenforced across servers.

</details>

## Week 9 · Document uploads · Data architecture

### Day 57

**Storage boundary** · HLD

Large file bytes and searchable metadata often have different access patterns.

**Try it** Design an invoice upload for 50 MB files. Draw a direct upload and a metadata API. Specify when the document becomes visible.

**Interview** What happens if the bytes arrive but the final callback is lost?

<details>
<summary>Check after your attempt</summary>

Keep an object key and status in the database. Authorize a scoped upload and verify the stored object before changing status to ready.

</details>

### Day 58

**Resumable transfer** · Both

Chunked uploads let a client retry a piece instead of the whole file.

**Try it** Split 50 MB into 8 MB pieces. Design the upload ID, part record and a repeated part request.

**Interview** How do you clean up unfinished uploads?

<details>
<summary>Check after your attempt</summary>

Six full pieces and one 2 MB piece. Key each by upload and part number. Check content identity and verify the final sequence before completion.

</details>

### Day 59

**Consistency and replicas** · HLD

A replica can serve older data until changes reach it.

**Try it** The UI lists invoices immediately after upload and sometimes shows nothing. Draw a timeline and choose a read path.

**Interview** Which views can tolerate a delay?

<details>
<summary>Check after your attempt</summary>

Read the newly written item from the primary, or use a version-aware read until a replica catches up. Compare latency, cost and freshness.

</details>

### Day 60

**Network partitions** · HLD

When peers cannot communicate, a system may need to reject some requests to preserve a single current answer.

**Try it** Two regions lose contact. Decide separately whether to allow invoice approvals and browsing old invoices. Explain the risk of each.

**Interview** What prevents two regions from both approving the same invoice?

<details>
<summary>Check after your attempt</summary>

Require a single authoritative writer or quorum for approvals and refuse writes where authority is uncertain. Permit clearly marked stale reads if acceptable.

</details>

### Day 61

**Cursor pagination** · LLD

A cursor identifies where to continue in a stable ordering.

**Try it** List invoices newest first. Three invoices have the same timestamp. Define a next-page query and test an insertion between pages.

**Interview** How could editing the sort key change later pages?

<details>
<summary>Check after your attempt</summary>

Order by created_at and unique ID descending. For the next page compare the pair with the last pair using <. Preserve tenant filters. A cursor alone does not freeze a snapshot.

</details>

### Day 62

**Schema migration** · Both

A staged migration keeps old and new code compatible while data changes.

**Try it** Replace a text status with a typed status in a running service. Write the order of release, backfill, validation and removal.

**Interview** What if an old writer updates a row during backfill?

<details>
<summary>Check after your attempt</summary>

Add a compatible field, support both versions, backfill safely, compare values, switch reads and remove the old field after the rollback window.

</details>

### Day 63

**Upload interview** · Both

A lifecycle diagram can show partial successes that a happy-path drawing misses.

**Try it** Design upload, processing and approval for documents. Show duplicate events, abandoned uploads and one tenant isolation rule.

**Interview** How can an operator find documents stuck in processing?

<details>
<summary>Check after your attempt</summary>

Name the source of truth for bytes, metadata and approval. Include a reconciliation job and a test for a repeated completion event.

</details>

## Week 10 · Knowledge search · Design an AI feature

### Day 64

**Retrieval boundary** · HLD

Search returns evidence. A generation step can use that evidence to draft an answer.

**Try it** For a support handbook, draw indexing and question answering as separate paths. Give one query where plain search is enough.

**Interview** Which part can still work if the model is unavailable?

<details>
<summary>Check after your attempt</summary>

Ingest a versioned document, split it, index passages, retrieve relevant evidence and cite the source. Decide when to skip generation.

</details>

### Day 65

**Chunking** · LLD

A chunk is the unit of text returned by retrieval. Boundaries can separate a rule from its exception.

**Try it** Write a six-sentence refund policy with an exception. Split it by fixed length and by section. Compare the answer to one question.

**Interview** How would you measure whether larger chunks help?

<details>
<summary>Check after your attempt</summary>

Keep the condition and exception together when possible. Preserve the parent ID and section. Inspect what context is duplicated by overlap.

</details>

### Day 66

**Hybrid retrieval** · Both

Keyword retrieval can match exact codes. Vector retrieval compares meaning using numeric representations of text.

**Try it** Create five sample articles. Compare matches for ERR42 and “my upload never finishes”. Sketch how to combine two ranked lists.

**Interview** Why could adding raw scores from two systems be misleading?

<details>
<summary>Check after your attempt</summary>

Try exact matching for the error code and semantic ranking for paraphrases. Merge by rank, deduplicate by article and evaluate both query types.

</details>

### Day 67

**Authorization boundary** · Both

Every retrieved passage must be eligible for the current user before it reaches a model or a response.

**Try it** Two tenants ask the same question about refunds. Draw how tenant identity and permissions constrain search and cache reuse.

**Interview** What happens immediately after a user loses access?

<details>
<summary>Check after your attempt</summary>

Use verified identity, apply access filters during retrieval and validate results. Scope cached responses to visibility and invalidate when access changes. Test with synthetic tenants.

</details>

### Day 68

**Evaluation set** · LLD

A labelled set lets you compare system changes against known examples.

**Try it** Write five questions with expected sources. The right source appears in the top three for four. Score retrieval and separately check answer support.

**Interview** Can retrieval improve while answers get worse?

<details>
<summary>Check after your attempt</summary>

Hit rate at 3 is 4/5 or 80%. For each generated claim record supporting text or mark unsupported. Add an unanswerable query and score abstention separately.

</details>

### Day 69

**Cost per request** · HLD

A cost estimate links workload, input size, output size and unit price.

**Try it** Use fictional prices of ₹0.10 per 1,000 input tokens and ₹0.40 per 1,000 output tokens. Estimate 10,000 requests with 2,000 in and 500 out each.

**Interview** What would you cut first and which quality metric would you monitor?

<details>
<summary>Check after your attempt</summary>

₹0.20 input plus ₹0.20 output gives ₹0.40 per request or ₹4,000 total. Add retrieval, retries and infrastructure separately.

</details>

### Day 70

**Search interview** · Both

An AI feature needs an explicit fallback when evidence is weak.

**Try it** Design a support assistant with citations for two tenants. Demonstrate a stale source, a model timeout and no relevant result.

**Interview** Which test would block a rollout?

<details>
<summary>Check after your attempt</summary>

Separate indexing freshness, retrieval quality and answer support. Return accessible sources on model timeout. Decline unsupported answers and track their rate.

</details>

## Week 11 · Incident assistant · Architecture capstone

### Day 71

**System context** · HLD

A context diagram shows the people, external systems and responsibilities around the system you own.

**Try it** Design a fictional incident assistant for a monitoring feed, an operator and a simulated job runner. Draw the boundary and list two non-goals.

**Interview** Who owns the final decision when a recommendation is wrong?

<details>
<summary>Check after your attempt</summary>

Keep real infrastructure changes out of this exercise. The assistant groups alerts and proposes a simulated action. The operator controls approval.

</details>

### Day 72

**Alert correlation** · LLD

Correlation combines related signals into an incident without losing the original evidence.

**Try it** Group synthetic alerts by tenant, service, symptom and a five-minute interval. Test a repeated alert ID and two unrelated services.

**Interview** How would you handle a late event?

<details>
<summary>Check after your attempt</summary>

Deduplicate event IDs first. Keep original times. Test adjacent windows and explain the risk of merging separate incidents or splitting one incident.

</details>

### Day 73

**Evidence collection** · HLD

Independent reads can run concurrently under a shared deadline.

**Try it** Logs take 150 ms, metrics 250 ms and history 400 ms. Compare sequential and parallel time. Show what to do if history times out.

**Interview** Which input is essential before a recommendation can be shown?

<details>
<summary>Check after your attempt</summary>

Ignoring overhead, sequential takes 800 ms and parallel takes 400 ms if resources allow. Label missing evidence. Never turn missing data into a confident diagnosis.

</details>

### Day 74

**Approval state machine** · LLD

A durable transition records which exact proposal a human approved.

**Try it** Model proposed, approved, rejected, expired and simulated. Write the guard for a changed proposal and double approval.

**Interview** What should happen when two reviewers disagree at the same time?

<details>
<summary>Check after your attempt</summary>

Bind approval to proposal ID and version, authorized reviewer and expiry. Update conditionally and record an audit event. A changed proposal needs fresh approval.

</details>

### Day 75

**Durable workflow** · Both

A checkpoint lets a workflow resume after a process restart. External effects still need a recovery strategy.

**Try it** A worker crashes after the simulator accepts a job but before saving the result. Draw a safe restart sequence.

**Interview** What should the operator see while the result is uncertain?

<details>
<summary>Check after your attempt</summary>

Use a stable operation ID, query the simulator or retry with the same supported idempotency key. Mark unknown outcomes for reconciliation. Keep an audit trail.

</details>

### Day 76

**Architecture decision record** · HLD

A decision record captures the context, options, consequences and a condition for revisiting a choice.

**Try it** Compare a database job table with a broker for 5 alerts per second, one consumer and a small team. Add a requirement for three independent consumers.

**Interview** Which requirement would reverse your recommendation?

<details>
<summary>Check after your attempt</summary>

A database table may suffice initially. Compare polling load, replay, fan-out, operational ownership and recovery. Define a measured trigger to reassess. Use guide/decision.md.

</details>

### Day 77

**Architecture defence** · Both

A strong design links each quality requirement to a mechanism and evidence.

**Try it** Present the assistant in 10 minutes. Map duplicate prevention, approval safety and recovery to one design choice and one test each.

**Interview** Why would the design still be safe if the language model returned nonsense?

<details>
<summary>Check after your attempt</summary>

Include one failure timeline, one rejected alternative and a rollback plan. State which pieces were simulated and what remains unverified.

</details>

## Week 12 · Interview week · Transfer the skill

### Day 78

**HLD mock · Chat** · HLD

A communication system must define when it considers a message accepted, delivered and read.

**Try it** In 35 minutes design one-to-one chat with offline delivery. Add reconnects and duplicate sends halfway through.

**Interview** How would you handle a message sent while switching networks?

<details>
<summary>Check after your attempt</summary>

Scope group chat out. Show durable acceptance, client message IDs, per-conversation order and a sync cursor. Explain two devices reconnecting.

</details>

### Day 79

**LLD mock · LRU cache** · LLD

A least-recently-used cache discards the entry that has gone longest without access.

**Try it** Implement get and put for capacity 2. Insert A and B, read A, insert C. Test updates and zero capacity.

**Interview** How would you keep average operations constant time without an ordered mapping?

<details>
<summary>Check after your attempt</summary>

Evict B. Use an ordered mapping or a dictionary plus a doubly linked list. State whether updating a value refreshes recency and why.

</details>

### Day 80

**HLD mock · Job scheduler** · HLD

A lease gives one worker a time-limited claim. A stale worker may still finish late.

**Try it** Design delayed report jobs. Kill a worker midway, restart it after reassignment and show how to handle stale completion.

**Interview** What happens to a job that always fails?

<details>
<summary>Check after your attempt</summary>

Use a durable scheduled time, conditional claim and increasing claim version. Reject stale completions at the store. Handle external effects with a stable operation ID.

</details>

### Day 81

**LLD mock · Expense sharing** · LLD

A money allocation must preserve the exact total, including rounding remainders.

**Try it** Split ₹100 equally among three people in paise. Write split(total, ids) with deterministic rounding and tests for empty or duplicate IDs.

**Interview** How would you add weighted shares without changing callers?

<details>
<summary>Check after your attempt</summary>

For sorted unique IDs give 3,334, 3,333 and 3,333 paise. Assert sum, fairness and deterministic results. Define the policy for refunds.

</details>

### Day 82

**Architecture mock · Migration** · HLD

A migration plan needs a reversible sequence and observable success criteria.

**Try it** Extract notification delivery from an existing application without double sending. Draw the cutover and rollback sequence.

**Interview** What signal makes you stop the rollout?

<details>
<summary>Check after your attempt</summary>

Shadow the new decision path without sending. Compare results, choose one active sender per job, canary by tenant and preserve deduplication history across rollback.

</details>

### Day 83

**Mixed mock · Ticketing** · Both

Changing one constraint tests whether a design rests on explicit assumptions.

**Try it** Redesign ticket booking from a blank page in 45 minutes. At minute 20 introduce a second region. At minute 30 code the seat claim.

**Interview** Which part would you postpone if your team had two weeks?

<details>
<summary>Check after your attempt</summary>

Compare against your first attempt only after finishing. Highlight the write authority, failover rule, version guard and uncertain payment handling.

</details>

### Day 84

**Portfolio review** · Both

A useful case study shows how evidence changed a decision.

**Try it** Pick your strongest HLD, LLD and capstone. Link them in the README. Retell one in five minutes, score it and repair the weakest section.

**Interview** If you could run just one experiment before launch, what would it be?

<details>
<summary>Check after your attempt</summary>

For each, show a requirement, an artifact, a failure case and a decision you revised. Label measured results, estimates and unimplemented ideas separately.

</details>
