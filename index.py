<!DOCTYPE html>
<html lang="en">

<!-- make nav sticky -->
<!-- 2 change min max values -->
<!-- 3 fouth child weird in css change it? line 131, 134 and pick new color scheme -->

<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Wanderlines — Lecture 2 Starter</title>

  <!-- Link the reset and style .css files -->
   <link rel="stylesheet" href="lecture2_code/lecture-2-starter/css/reset.css">
   <link rel="stylesheet" href="lecture2_code/lecture-2-starter/css/style.css">
</head>
<body>

  <!-- ============================================================
       LARGE STICKY HEADER
       Required: must remain visible while the user scrolls.
       ============================================================ -->
  <header>
    <div class="brand">
      <h1>Wanderlines</h1>
      <p class="tagline">A travel blog about how you get there.</p>
    </div>
    <nav>
      <a href="#gallery-grid">Grid Gallery</a>
      <a href="#gallery-flex">Flex Gallery</a>
      <a href="#about">About</a>
    </nav>
  </header>

  <main>

    <!-- ============================================================
         SECTION 1 — Photo gallery, styled with display: grid + minmax()
         At least 10 cards. Each card = image + heading + description.
         ============================================================ -->
    <section id="grid-gallery">
      <header>
        <h2>Ireland — Grid Gallery</h2>
        <p>Style this <code>.grid</code> with <strong>display: grid</strong> and
        <code>repeat(auto-fill, minmax(220px, 1fr))</code> in styles.css.</p>
      </header>

      <div class="grid">
        <figure>
          <img src="css/photos/branch_summit_howth.jpeg"
               alt="REPLACE: summit of howth peninsula, with a view of the sea and cliff edge in the distance">
          <figcaption>Howth Sea View</figcaption>
        </figure>

        <figure>
          <img src="css/photos/brother_hubbard_coronation_chicken.jpeg"
               alt="REPLACE: close-up of a plate of coronation chicken, with potato leek soup">
          <figcaption>Brother Hubbard</figcaption>
        </figure>

        <figure>
          <img src="css/photos/christ_church_dublin.jpeg"
               alt="REPLACE: street view with intricate lampost and christ church in backround">
          <figcaption>Christ Church</figcaption>
        </figure>

        <figure>
          <img src="css/photos/facebook_headquarters_dublin.jpeg"
               alt="REPLACE: checkered pattern of glass windows on facebook offices">
          <figcaption>Facebook Headquarters</figcaption>
        </figure>

        <figure>
          <img src="css/photos/harp_bridge_dublin.jpeg"
               alt="REPLACE: harp bridge over river liffey, with city skyline in background">
          <figcaption>Harp Bridge</figcaption>
        </figure>

        <figure>
          <img src="css/photos/howth_boat.jpeg"
               alt="REPLACE: trail of howth cliff walk leading to sea and sailboat on water">
          <figcaption>Howth Sailboat</figcaption>
        </figure>

        <figure>
          <img src="css/photos/howth_cliffs.jpeg"
               alt="REPLACE: cliff edge with grassy hill and ocean in background">
          <figcaption>Howth Cliffs</figcaption>
        </figure>

        <figure>
          <img src="css/photos/howth_roadsign.jpeg"
               alt="REPLACE: howth people crossing roadsign with two figures holding hands">
          <figcaption>Howth Roadsign</figcaption>
        </figure>

        <figure>
          <img src="css/photos/Iveagh_garden_squirell.jpeg"
               alt="REPLACE: squirrel at statue base">
          <figcaption>Iveagh Gardens Squirrel</figcaption>
        </figure>

        <figure>
          <img src="css/photos/post_office_dublin.jpeg"
               alt="REPLACE: dublin post office clock with pidgeon sitting above harp relief">
          <figcaption>Dublin Post Office</figcaption>
        </figure>

        <figure>
          <img src="css/photos/guiness_glass.jpeg"
               alt="REPLACE: close-up of a pint of guiness with the harp logo on the glass">
          <figcaption>Guiness Glass</figcaption>
        </figure>
      </div>
    </section>

    <!-- ============================================================
         SECTION 2 — Photo gallery, styled with display: flex
         At least 10 cards. Same content shape; different layout.
         ============================================================ -->
    <section id="flex-gallery">
      <header>
        <h2>Food & Drink — Flex Gallery</h2>
        <p>Style this <code>.flex</code> with <strong>display: flex</strong>,
        <code>flex-wrap: wrap</code>, and <code>flex: 1 0 250px; </code> on the figures.</p>
      </header>

      <div class="flex">
        <figure>
          <img src="https://picsum.photos/seed/breakfast/640/420"
               alt="REPLACE: specific description">
          <figcaption>Full Irish breakfast</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/pub/640/420"
               alt="REPLACE: specific description">
          <figcaption>Pub in Temple Bar</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/seafood/640/420"
               alt="REPLACE: specific description">
          <figcaption>Seafood chowder</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/scones/640/420"
               alt="REPLACE: specific description">
          <figcaption>Cream tea</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/whiskey/640/420"
               alt="REPLACE: specific description">
          <figcaption>Distillery tour</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/coffee/640/420"
               alt="REPLACE: specific description">
          <figcaption>Morning coffee</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/farmers/640/420"
               alt="REPLACE: specific description">
          <figcaption>Farmers market</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/cheese/640/420"
               alt="REPLACE: specific description">
          <figcaption>Local cheese plate</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/stew/640/420"
               alt="REPLACE: specific description">
          <figcaption>Beef and Guinness stew</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/bread/640/420"
               alt="REPLACE: specific description">
          <figcaption>Soda bread</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/dessert/640/420"
               alt="REPLACE: specific description">
          <figcaption>Apple tart</figcaption>
        </figure>

        <figure>
          <img src="https://picsum.photos/seed/pint/640/420"
               alt="REPLACE: specific description">
          <figcaption>The perfect pint</figcaption>
        </figure>
      </div>
    </section>

    <section id="about">
      <h2>About this site</h2>
      <p>This is a class assignment. Replace this paragraph with a short blurb
      about your trip and what kind of accessibility considerations you put into
      the design.</p>
    </section>

  </main>

  <footer>
    <p>&copy; 2026 Colleen van Lent; Built for Accessible Web Design Lecture 2</p>
  </footer>

</body>
</html>
