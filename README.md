# Ex08 CAMU Schedule using Bootstrap
## Date:11-12-26

## AIM:
To design a responsive and visually appealing CAMU Schedule using Bootstrap.

## DESIGN STEPS:

### Step 1:
Clone the repository from GitHub.

### Step 2:
Create Django Admin project.

### Step 3:
Create a New App under the Django Admin project.

### Step 4:
Add the Bootstrap CDN link inside the ```<head>``` section.

### Step 5:
Insert a table element with Bootstrap table classes.

### Step 6:
Construct the complete table.

### Step 7:
Add a header/footer displaying copyright information.

### Step 8:
Publish the website in the LocalHost.

## PROGRAM :
```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Class Schedule | My CAMU</title>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <style>
    :root {
      --page-bg: #fdf2f8;
      --header-from: #7e22ce;
      --header-to: #c026d3;
      --card-bg: #ffffff;
      --ink: #4a044e;
      --muted: #9d6aa5;
      --line: #f5d0fe;
      --head-bg: #fae8ff;
      --today-bg: #fdf4ff;
      --today-line: #c026d3;
      --lunch-bg: #fff7ed;
      --lunch-ink: #c2410c;
    }

    body {
      background: var(--page-bg);
      color: var(--ink);
    }

    .schedule-header {
      background: linear-gradient(135deg, var(--header-from), var(--header-to));
      color: #fff;
      border-radius: 0 0 28px 28px;
    }

    .schedule-header .eyebrow {
      letter-spacing: .12em;
      color: #fbcfe8;
    }

    .schedule-header .tagline { color: #f5d0fe; }

    .card {
      border-radius: 20px;
      overflow: hidden;
      background: var(--card-bg);
      box-shadow: 0 16px 44px rgba(162, 28, 175, .14);
    }

    .card-top { border-bottom: 1px solid var(--line); }

    .schedule-table {
      min-width: 820px;
      --bs-table-bg: transparent;
      --bs-table-border-color: var(--line);
      --bs-table-hover-bg: var(--today-bg);
    }

    .schedule-table thead th {
      background: var(--head-bg);
      color: var(--ink);
      white-space: nowrap;
      text-transform: uppercase;
      font-size: .75rem;
      letter-spacing: .06em;
    }

    .schedule-table tbody th { color: var(--muted); font-weight: 600; white-space: nowrap; }
    .schedule-table td { padding: .6rem; }

    .slot {
      display: block;
      padding: .5rem .65rem;
      border-radius: 12px;
      border-left: 4px solid;
      line-height: 1.25;
    }

    .slot .class-name { font-weight: 650; display: block; }
    .slot small { opacity: .8; }

    .math { background: #ede9fe; border-color: #7c3aed; color: #5b21b6; }
    .phy  { background: #cffafe; border-color: #0891b2; color: #155e75; }
    .chem { background: #dcfce7; border-color: #16a34a; color: #166534; }
    .eng  { background: #ffe4e6; border-color: #e11d48; color: #9f1239; }
    .cs   { background: #fef3c7; border-color: #d97706; color: #92400e; }
    .proj { background: #e0e7ff; border-color: #4f46e5; color: #3730a3; }

    .lunch-row td, .lunch-row th { background: var(--lunch-bg) !important; color: var(--lunch-ink); }

    .is-today { background: var(--today-bg) !important; }
    thead th.is-today { color: var(--today-line); box-shadow: inset 0 -3px 0 var(--today-line); }

    .legend span {
      display: inline-flex; align-items: center; gap: .4rem;
      font-size: .8rem; margin: .15rem .9rem .15rem 0; color: var(--muted);
    }
    .legend i { width: 12px; height: 12px; border-radius: 4px; display: inline-block; }

    footer { color: var(--muted); }
  </style>
</head>
<body>
  <header class="schedule-header py-4 py-md-5">
    <div class="container">
      <p class="eyebrow small text-uppercase fw-semibold mb-2">My CAMU</p>
      <h1 class="h2 mb-1">Class schedule</h1>
      <p class="tagline mb-0">Your week, colour-coded by subject.</p>
    </div>
  </header>

  <main class="container py-4 py-md-5">
    <section class="card border-0" aria-labelledby="timetable-title">
      <div class="card-body p-0">
        <div class="card-top p-3 p-md-4">
          <h2 id="timetable-title" class="h5 mb-1">Weekly timetable</h2>
          <p class="small mb-2" style="color: var(--muted)">Sample schedule &middot; today&rsquo;s column is highlighted</p>
          <div class="legend">
            <span><i style="background:#7c3aed"></i>Mathematics</span>
            <span><i style="background:#0891b2"></i>Physics</span>
            <span><i style="background:#16a34a"></i>Chemistry</span>
            <span><i style="background:#e11d48"></i>English</span>
            <span><i style="background:#d97706"></i>Computer Science</span>
            <span><i style="background:#4f46e5"></i>Project Work</span>
          </div>
        </div>
        <div class="table-responsive">
          <table class="table table-bordered table-hover align-middle mb-0 schedule-table" id="timetable">
            <thead>
              <tr>
                <th scope="col" class="ps-3">Time</th>
                <th scope="col" data-day="1">Monday</th>
                <th scope="col" data-day="2">Tuesday</th>
                <th scope="col" data-day="3">Wednesday</th>
                <th scope="col" data-day="4">Thursday</th>
                <th scope="col" data-day="5">Friday</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <th scope="row" class="ps-3">9:00 – 10:00</th>
                <td><span class="slot cs"><span class="class-name">Computer Science</span><small>Lab 1</small></span></td>
                <td><span class="slot math"><span class="class-name">Mathematics</span><small>Room 201</small></span></td>
                <td><span class="slot cs"><span class="class-name">Computer Science</span><small>Lab 1</small></span></td>
                <td><span class="slot phy"><span class="class-name">Physics</span><small>Room 105</small></span></td>
                <td><span class="slot eng"><span class="class-name">English</span><small>Room 110</small></span></td>
              </tr>
              <tr>
                <th scope="row" class="ps-3">10:15 – 11:15</th>
                <td><span class="slot math"><span class="class-name">Mathematics</span><small>Room 201</small></span></td>
                <td><span class="slot phy"><span class="class-name">Physics</span><small>Room 105</small></span></td>
                <td><span class="slot eng"><span class="class-name">English</span><small>Room 110</small></span></td>
                <td><span class="slot cs"><span class="class-name">Computer Science</span><small>Lab 1</small></span></td>
                <td><span class="slot cs"><span class="class-name">Computer Science</span><small>Lab 1</small></span></td>
              </tr>
              <tr>
                <th scope="row" class="ps-3">11:30 – 12:30</th>
                <td><span class="slot eng"><span class="class-name">English</span><small>Room 110</small></span></td>
                <td><span class="slot cs"><span class="class-name">Computer Science</span><small>Lab 1</small></span></td>
                <td><span class="slot math"><span class="class-name">Mathematics</span><small>Room 201</small></span></td>
                <td><span class="slot chem"><span class="class-name">Chemistry</span><small>Lab 2</small></span></td>
                <td><span class="slot math"><span class="class-name">Mathematics</span><small>Room 201</small></span></td>
              </tr>
              <tr class="lunch-row">
                <th scope="row" class="ps-3">12:30 – 1:30</th>
                <td colspan="5" class="text-center fw-semibold">Lunch break</td>
              </tr>
              <tr>
                <th scope="row" class="ps-3">1:30 – 2:30</th>
                <td><span class="slot phy"><span class="class-name">Physics</span><small>Room 105</small></span></td>
                <td><span class="slot chem"><span class="class-name">Chemistry</span><small>Lab 2</small></span></td>
                <td><span class="slot phy"><span class="class-name">Physics</span><small>Room 105</small></span></td>
                <td><span class="slot math"><span class="class-name">Mathematics</span><small>Room 201</small></span></td>
                <td><span class="slot proj"><span class="class-name">Project Work</span><small>Room 204</small></span></td>
              </tr>
              <tr>
                <th scope="row" class="ps-3">2:45 – 3:45</th>
                <td><span class="slot chem"><span class="class-name">Chemistry</span><small>Lab 2</small></span></td>
                <td><span class="slot proj"><span class="class-name">Project Work</span><small>Room 204</small></span></td>
                <td><span class="slot chem"><span class="class-name">Chemistry</span><small>Lab 2</small></span></td>
                <td><span class="slot eng"><span class="class-name">English</span><small>Room 110</small></span></td>
                <td><span class="slot phy"><span class="class-name">Physics</span><small>Room 105</small></span></td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </section>
  </main>

  <footer class="container py-3 text-center small">
    &copy; {% now "Y" %} My CAMU
  </footer>

  <script>
    (function () {
      var today = new Date().getDay(); // 1 = Monday ... 5 = Friday
      if (today < 1 || today > 5) return;
      document.querySelectorAll("#timetable tr").forEach(function (row) {
        if (row.classList.contains("lunch-row")) return;
        var cell = row.children[today];
        if (cell) cell.classList.add("is-today");
      });
    })();
  </script>
</body>
</html>
```

## OUTPUT:
![alt text](image.png)

## RESULT:
A responsive and visually appealing CAMU Schedule web page using Bootstrap is designed successfully.
