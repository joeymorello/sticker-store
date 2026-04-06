<div class="product-description">

<h2>{{ design_title }}</h2>

<p class="product-intro">
  Add some personality to your gear with the <strong>{{ design_title }}</strong> sticker,
  designed by <strong>{{ artist_name }}</strong>.
</p>

<h3>Sticker Details</h3>

<table class="product-specs">
  <tr>
    <td><strong>Type</strong></td>
    <td>{{ sticker_type_label }}</td>
  </tr>
  <tr>
    <td><strong>Size</strong></td>
    <td>{{ size_label }}" ({{ width_inches }}" x {{ height_inches }}")</td>
  </tr>
  <tr>
    <td><strong>Material &amp; Finish</strong></td>
    <td>Premium vinyl with a {{ material_finish }} finish</td>
  </tr>
  <tr>
    <td><strong>Shape</strong></td>
    <td>{{ shape_label }}</td>
  </tr>
</table>

<h3>What Is a {{ sticker_type_label }} Sticker?</h3>

{% if sticker_type == "die-cut" %}
<p>
  Die-cut stickers are precision-cut to follow the exact contour of the design,
  with no extra background material. They look clean, professional, and stand out
  on any surface.
</p>
{% elif sticker_type == "kiss-cut" %}
<p>
  Kiss-cut stickers come on a square backing sheet for easy peeling. The cut goes
  through the top vinyl layer but not the backing, making them simple to apply
  without bending or tearing the design.
</p>
{% elif sticker_type == "sheet" %}
<p>
  Sticker sheets include multiple designs on a single sheet, perfect for mixing
  and matching. Peel off individual stickers as you need them.
</p>
{% elif sticker_type == "bumper" %}
<p>
  Bumper stickers are built tough. Designed for outdoor use on vehicles and
  equipment, they handle sun, rain, and road grime without fading or peeling.
</p>
{% endif %}

<h3>Durability</h3>

<ul>
  <li><strong>Water Resistant:</strong> {{ "Yes" if water_resistant else "No" }}</li>
  <li><strong>Use:</strong> {{ indoor_outdoor_use | capitalize }} use</li>
  <li>UV-resistant inks that hold up over time</li>
  <li>Strong adhesive that stays put without leaving residue on removal</li>
</ul>

<h3>Care Instructions</h3>

<ul>
  <li>Apply to a clean, dry surface for best adhesion</li>
  <li>Smooth from center outward to avoid air bubbles</li>
  <li>Avoid applying in extreme cold (below 50&deg;F / 10&deg;C)</li>
  <li>To clean, wipe gently with a damp cloth &mdash; avoid harsh solvents</li>
</ul>

<h3>About the Artist</h3>

<p>
  This design was created by <strong>{{ artist_name }}</strong>. Support independent
  artists by sharing and tagging your sticker photos!
</p>

</div>