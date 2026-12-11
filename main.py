import os

# Draft candidates (judged on: robots taking over everyday life, a specific
# routine/chore/gadget, a fresh twist only this joke could have, lands on
# first read, tight wording with no stock robot template):
# 1. "My robot vacuum knows the floor plan, my schedule, and exactly which
#    chair leg to bump when guests are watching."
#    - Specific gadget and social embarrassment; takeover stakes are low.
# 2. "The robots didn't storm the city; my fridge started ordering kale and
#    my toothbrush now grades my effort."
#    - Good anti-invasion angle; kale is a slightly stock health gag.
# 3. "I knew robots had moved in when my vacuum started leaving one crumb
#    behind, like rent."
#    - Fresh and very tight, but maybe too slight against fuller entries.
# 4. "My smart fridge ordered oat milk, my vacuum renamed itself
#    'Landlord', and now I knock before entering the kitchen."
#    - Clear takeover image; three beats, middle one carries the laugh.
# 5. "The robot vacuum doesn't clean under the couch anymore; it sits
#    there, knowing what I dropped, waiting for me to admit it."
#    - Specific and deadpan, but the turn arrives slowly.
# 6. "My toothbrush gives me a B-minus, my fridge hides the cheese, and my
#    vacuum has started a union with the mop."
#    - Lively list; union beat drifts from takeover into generic whimsy.
# 7. "My robot vacuum got stuck on a sock, beeped for help, then called it
#    'hostile terrain', so now I apologise to the laundry."
#    - Very specific twist; apologising to laundry needs a small leap.
# 8. "I ask the speaker for music, the thermostat for mercy, and the vacuum
#    where I left my keys. It knows. It always knows."
#    - Recognisable dependence, but 'it always knows' is a worn template.
# 9. "My fridge auto-orders salad after pizza night, which is how I learned
#    the robots aren't ruling us, they're parenting us."
#    - Best turn: fresh parenting reframe on a specific routine. Adding a
#      second graded gadget can prove the pattern before the reveal.
# 10. "Robot takeover update: the vacuum maps the house, the fridge judges
#     the leftovers, and the doorbell has seen things it won't discuss."
#     - Punchy list, but doorbell secrecy is a familiar smart-home joke.

# Revision: 'moved in' echoes the title, the B-minus toothbrush is a second
# exact proof of being managed, and the parenting turn stays last.
TEXT = "I knew the robots had moved in when my fridge auto-ordered salad after pizza night and my toothbrush gave me a B-minus: they're not taking over, they're parenting us."

assert 1 <= len(TEXT) <= 240
assert "\n" not in TEXT

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT + "\n")
