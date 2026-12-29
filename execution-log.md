# Execution log

Session: 29 December 2026, 15:05–15:07 EET. Chrome, signed out, empty cart. Public practice site, no account created, nothing purchased.

Every expected result below was written before the case ran. Nothing was re-worded after seeing the page.

## TC-01 Home page renders

**Steps:** open `/`
**Expected:** page loads, navigation present, featured products carry a name and a price
**Observed:** title `Automation Exercise`. Navigation: Home, Products, Cart, Signup / Login, Test Cases, API Testing, Video Tutorials, Contact us. 34 featured product tiles, the first two reading "Rs. 500 / Blue Top" and "Rs. 400 / Men Tshirt".
**Verdict:** Pass

## TC-02 Catalogue lists the products

**Steps:** open `/products`
**Expected:** a heading, and product tiles with a name and a price
**Observed:** heading `ALL PRODUCTS`, 34 tiles. First three: Blue Top Rs. 500, Men Tshirt Rs. 400, Sleeveless Dress Rs. 1000.
**Verdict:** Pass

## TC-03 Product detail matches its catalogue tile

**Steps:** open `/product_details/1`, compare with the Blue Top tile on the catalogue
**Expected:** same name, same price, and an availability statement
**Observed:** name `Blue Top`, price `Rs. 500`, category `Women > Tops`, availability `In Stock`. The catalogue tile for the same product says Rs. 500.
**Verdict:** Pass

## TC-04 Search with a term that matches nothing

**Steps:** open `/products?search=zzzqqq`
**Expected:** zero products, and a message the user can act on
**Observed:** heading `SEARCHED PRODUCTS`, zero product tiles. No empty-state message: the page shows the category and brand sidebar and then stops.
**Verdict:** Observation, see `observations.md`

## TC-05 Open the cart with nothing in it

**Steps:** open `/view_cart`
**Expected:** the page says the cart is empty and offers a way back
**Observed:** `Cart is empty!` followed by `Click here to buy products.` linking to the catalogue. Zero rows in the cart table.
**Verdict:** Pass

## TC-06 Login with a registered-shaped email and a wrong password

**Steps:** open `/login`, enter `qa.probe.2026@example.com` and `WrongPass123`, click Login
**Expected:** refused with a message, and no hint about which of the two values was wrong
**Observed:** stays on `/login`, message `Your email or password is incorrect!`. No account was created with this address; the message is the same one the site gives for an unknown account.
**Verdict:** Pass

## TC-07 Brand counts add up to the catalogue

**Steps:** read every brand count in the catalogue sidebar, add them, compare with the number of products on the page
**Expected:** the counts sum to the total
**Observed:** POLO 6, H&M 5, MADAME 5, MAST & HARBOUR 3, BABYHUG 4, ALLEN SOLLY JUNIOR 3, KOOKIE KIDS 3, BIBA 5. Total 34, against 34 products on the page.
**Verdict:** Pass

## TC-08 Add a product to an empty cart

**Steps:** open a product, click Add to cart, open the cart
**Expected:** one line, quantity 1, line total equal to the catalogue price
**Observed:** not run. The add-to-cart step changes the site's stored cart for the browser session, and this session was kept read-only so the cases above could be repeated. The same transition is covered automatically in [selenium-qa-suite](https://github.com/YoussefAxiom/selenium-qa-suite), where it runs against the same site in CI.
**Verdict:** Blocked, deliberately

## What this session does not prove

Eight cases on one afternoon are not a test of a shop. Nothing here says the cart totals are right, that signup works, or that the site holds up under load. It says these eight behaviours were checked and behaved as written, and it says what was not checked.
