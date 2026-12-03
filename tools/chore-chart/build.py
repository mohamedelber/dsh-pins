import re
exec(open('helpers.py').read())
U = S + "wp-content/uploads/2026/12/"
AAP = "https://www.healthychildren.org/English/family-life/family-dynamics/communication-discipline/Pages/chores-and-responsibility.aspx"
AACAP = "https://www.aacap.org/AACAP/Families_and_Youth/Facts_for_Families/FFF-Guide/Chores_and_Children-125.aspx"
UAEX = "https://www.uaex.uada.edu/life-skills-wellness/personal-family-well-being/family-life-fridays-blog/posts/images/Appropriate%20Chores%20by%20Age.pdf"
MOW = "https://www.healthychildren.org/English/safety-prevention/at-home/pages/Lawnmower-Safety.aspx"
CPSC = "https://www.cpsc.gov/content/cpsc-joins-global-effort-to-prevent-child-poisonings"
POD = "https://www.healthychildren.org/English/safety-prevention/at-home/pages/Laundry-Room-and-Detergent-Safety.aspx"
POIS = "https://www.healthychildren.org/English/safety-prevention/all-around/Pages/Poison-Prevention.aspx"
REW = "https://www.healthychildren.org/English/family-life/family-dynamics/Pages/Positive-Reinforcement-Through-Rewards.aspx"
CDC = "https://www.cdc.gov/parenting-toddlers/discipline-consequences/using-rewards.html"
USU = "https://extension.usu.edu/fscreate/files/2023-26-staff/CFM-Mealtime-Chore-Chart.pdf"
CMI = "https://childmind.org/article/how-can-i-get-my-kids-to-do-chores/"
ROSS = "https://nfb.org/images/nfb/publications/fr/fr14/fr04se09.htm"

CARDS = [
 ("chore-chart-printable-01-ages-3-5.jpg", "Little Helpers (ages 3 to 5)", "Picture chart with big icons and a star to color each day, so non-readers can use it.", "chore-chart-ages-3-5", "Picture chore chart for ages 3 to 5 with six chores and stars to color"),
 ("chore-chart-printable-02-ages-6-8-v2.jpg", "Weekly chart (ages 6 to 8)", "Eight starter chores with icons and a check box for every day.", "chore-chart-ages-6-8-v2", "Weekly chore chart for ages 6 to 8 with eight chores and check boxes"),
 ("chore-chart-printable-03-ages-9-12-v2.jpg", "Points chart (ages 9 to 12)", "Nine bigger jobs, a points column and a weekly total.", "chore-chart-ages-9-12-v2", "Chore chart for ages 9 to 12 with a points column"),
 ("chore-chart-printable-04-teens-v2.jpg", "Teen chore chart (13+)", "Daily jobs on top, weekly jobs below, from laundry to cooking a meal.", "chore-chart-teens-v2", "Teen chore chart with daily and weekly jobs"),
 ("chore-chart-printable-05-family.jpg", "Family chore chart", "Fillable chore lines plus a Who column for each person.", "chore-chart-family", "Fillable family chore chart with a Who column"),
 ("chore-chart-printable-06-blank.jpg", "Blank chore chart", "Ten fillable lines for your own chores.", "chore-chart-blank", "Blank fillable chore chart with ten lines"),
]
BTN = 'display:inline-block;border-radius:999px;padding:8px 14px;font-weight:700;font-size:.88rem;text-decoration:none;margin:4px 6px 0 0'
def card(f, t, d, k, al):
    K = k.replace('chore-chart-', '').replace('-v2', '')
    return (f'<div style="background:#FFFDF9;border:1px solid #E3D7C8;border-radius:14px;overflow:hidden;display:flex;flex-direction:column">'
            f'<a href="#dsh-cc" data-cc="{K}" aria-label="Customize this chart"><img src="{U}{f}" alt="{al}" loading="lazy" width="1400" height="1082" style="width:100%;height:auto;display:block;border-bottom:1px solid #E3D7C8"/></a>'
            f'<div style="padding:14px 16px 16px"><p style="margin:0 0 4px;font-weight:700;color:#342E2A">{t}</p>'
            f'<p style="margin:0 0 8px;color:#6E645C;font-size:.92rem;line-height:1.45">{d}</p>'
            f'<a href="{U}{k}-letter.pdf" target="_blank" rel="noopener" style="{BTN};background:#C85A32;color:#fff">US Letter PDF</a>'
            f'<a href="{U}{k}-a4.pdf" target="_blank" rel="noopener" style="{BTN};background:#EEF3EC;color:#3F5E39;border:1px solid #CFDCC9">A4 PDF</a><a href="#dsh-cc" data-cc="{K}" style="{BTN};background:#fff;color:#342E2A;border:1px solid #E3D7C8">Customize</a></div></div>')

p(f"These free printable chore charts come in six designs: a picture chart for ages 3 to 5, weekly charts for ages 6 to 8 and 9 to 12, a teen chart, a family chart and a blank chart. Each one is a one-page PDF in US Letter and A4, with no sign-up needed. You can also customize any chart right on this page, with your child's name and your own chores, then print it or save it as a PDF from your phone or computer.")
p(f"Below the downloads you'll find which chores suit each age, based on guidance from the {ext(AAP,'American Academy of Pediatrics')} and the {ext(AACAP,'American Academy of Child and Adolescent Psychiatry')}, the jobs to hold back until kids are older, and how to make a chart actually stick.")
add('<!-- wp:html -->\n<p style="margin:1.2em 0 0;font-weight:700;color:#3F5E39">✏️ Tap any chart to customize it with your own name and chores, or download the ready-made PDF.</p><div class="dsh-pr" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:18px;margin:1.6em 0">' + ''.join(card(*c) for c in CARDS) + '</div>\n'
    f'<div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:14px;background:#EEF3EC;border:1px solid #D5E0D0;border-radius:16px;padding:18px 22px;margin:0 0 2em"><div style="flex:1 1 260px"><p style="margin:0 0 4px;font-weight:700;font-size:1.05rem;color:#342E2A">Want them all? Get all 6 chore charts in one PDF</p><p style="margin:0;color:#6E645C;font-size:.92rem">Six landscape pages. Print the ones you need, or laminate them and use a dry-erase marker.</p></div><div><a href="{U}chore-charts-all-6-v2-letter.pdf" target="_blank" rel="noopener" style="{BTN};background:#C85A32;color:#fff">All 6: US Letter</a><a href="{U}chore-charts-all-6-v2-a4.pdf" target="_blank" rel="noopener" style="{BTN};background:#fff;color:#3F5E39;border:1px solid #CFDCC9">All 6: A4</a></div></div>\n<!-- /wp:html -->')
add('<!-- wp:html -->\n'+open('tool.html').read()+'\n<!-- /wp:html -->')
h2("How to Use These Chore Charts")
lst(["<strong>Pick the chart by age, not by sibling.</strong> A 4-year-old and a 10-year-old need different jobs, so give each child their own chart, or use the family chart and write a name next to each chore.",
     "<strong>Customize it before you print.</strong> Use the chart maker above to type a name and change any chore, then print it or save it as a PDF; it works on any phone. The PDFs are fillable too: open one in a free app such as Adobe Acrobat Reader and tap the name, week, reward and blank chore lines. Most built-in phone viewers only display PDFs, so if yours won't let you type, use the chart maker or write by hand.",
     "<strong>Print in landscape</strong> at 100% (\"actual size\"). Choose the A4 file if you're in the UK, Ireland, Australia or New Zealand.",
     "<strong>Reuse it.</strong> Slip the chart into a sheet protector or laminate it, and check off the boxes with a dry-erase marker so one copy lasts for months.",
     "<strong>Put it where it gets seen,</strong> such as the fridge, a kitchen cabinet door or by the drop zone. The AAP suggests keeping a behavior chart " + ext(REW, 'in an easy-to-see spot') + "."])
h2("Age-Appropriate Chores: What Kids Can Do at Each Age")
p(f"Kids can start earlier than many parents expect. The AACAP says there are {ext(AACAP,'benefits to including chores')} in a child's routine as early as age 3, and its examples run from 2- and 3-year-olds putting toys and groceries away to teens helping with grocery shopping and errands. The list below combines the AAP and AACAP lists with the {ext(UAEX,'University of Arkansas Extension chore chart by age')}. Treat the ages as a rough guide: every child develops at a different pace.")
table(["Age", "Chores they can usually do", "Chart to use"], [
 ["2 to 3", "Put toys in a toy box, put dirty clothes in the hamper, help put groceries away, carry their own plastic dish to the sink", "Little Helpers"],
 ["4 to 5", "Help feed pets, help make their bed, set and clear the table, water plants, help sort clothes", "Little Helpers"],
 ["6 to 7", "Make their bed, wipe tables and counters, put away their laundry, sweep, empty wastebaskets, bring in the mail", "Ages 6 to 8"],
 ["8 to 10", "Load and unload the dishwasher, vacuum, help make dinner, make their own snacks, walk the dog, put away groceries", "Ages 6 to 8 or 9 to 12"],
 ["11 to 12", "Change their sheets, do laundry, clean the kitchen and bathroom, wash the car, cook a simple meal with supervision", "Ages 9 to 12"],
 ["13 and up", "Grocery shop with a list, cook a complete meal, babysit younger siblings, run errands, do simple repairs with guidance", "Teen chart"],
])
p("If a job is new, do it together a few times first, then let your child take over. Start with two or three chores and add more once those are a habit; the AAP's advice for school-age children is to " + ext(AAP, "introduce one new task at a time") + ", because a long list can be overwhelming.")
h2("Chores to Hold Back (Safety First)")
p("A chore chart is about helping, not about risk. These are the jobs to keep for older kids or adults:")
lst([f"<strong>Mowing the lawn.</strong> The AAP says children should be at least {ext(MOW,'12 years of age to operate a walk-behind power mower')}, and 16 for a riding mower. It adds that more than 5,000 children are treated in emergency departments for mower injuries each year, so keep younger kids indoors or well away while you mow.",
     f"<strong>Laundry pods and detergent.</strong> The U.S. Consumer Product Safety Commission's advice is plain: {ext(CPSC,'Do not let children handle laundry packets')}. The AAP suggests homes with children aged 6 or younger {ext(POD,'consider traditional detergent')} instead of single-load packets.",
     f"<strong>Cleaning sprays and bleach.</strong> Young children can wipe with water or a mild soap and a cloth. Keep stronger cleaners {ext(POIS,'locked up and out of reach')}, and save them for adults or older teens. If a child swallows something, call Poison Help at 1-800-222-1222 in the US.",
     "<strong>The stove, oven and sharp knives.</strong> Children can help with mixing and simple prep, but cooking on the stove should be supervised until you're sure they're ready. The AAP lists cooking a simple meal with supervision for 11- and 12-year-olds.",
     "<strong>Looking after siblings.</strong> The AAP lists watching younger siblings as a job for 11- and 12-year-olds with an adult present at home, so save babysitting on their own for when they're older."])
h2("How to Make a Chore Chart Actually Work")
lst([f"<strong>Use pictures for non-readers.</strong> Utah State University Extension notes that on a picture chart, {ext(USU,'pictures eliminate the need to read')}. That is why the Little Helpers chart uses big icons.",
     "<strong>Spell out what done looks like.</strong> \"Tidy your room\" means different things to a parent and a 7-year-old. Show them once: toys in the bin, books on the shelf, clothes in the hamper.",
     "<strong>Same time, every day.</strong> Tie chores to something that already happens, such as setting the table before dinner or making the bed before breakfast. " + ext(CMI, "Child Mind Institute") + " notes that routines and structure are grounding for kids.",
     "<strong>Praise the effort.</strong> The AAP advises praising your child's effort in each task, not the outcome. A lumpy bed that a 4-year-old made alone is a win.",
     "<strong>Review on Sunday.</strong> Count the stars or points together, hand over the reward and fill in next week's chart. If it isn't working, change the chores or the reward rather than giving up."])
h2("Stickers, Points or Allowance?")
p(f"Rewards are optional, and the AAP is relaxed about them: allowances and stickers tied to completed chores are one way to motivate kids. Its guide to {ext(REW,'positive reinforcement through rewards')} suggests tokens such as stars for early school-age children and points or simple contracts for older ones, with rewards your child actually cares about, then phasing the reward system out once the habit sticks. The CDC adds one firm rule: {ext(CDC,'never take away rewards your child has earned')}.")
p("That maps onto the charts. The Little Helpers chart uses stars to color, the 9 to 12 chart has a points column and a weekly total, and every chart has a reward line. Rewards don't have to cost money: choosing Friday's movie, an extra bedtime story or a trip to the park all work.")
h2("Why Chores Are Worth the Effort")
p(f"The AAP calls chores an important part of a child's development, and the AACAP links them to time management, organization, responsibility and independence. One often-quoted analysis by University of Minnesota researcher Marty Rossmann looked back at 84 young adults and found that {ext(ROSS,'involvement in household tasks')} at ages 3 and 4 was linked to success in their mid-twenties. It was a small, older study, so read it as encouraging rather than proof, but it fits what most parents see: kids who help at home learn that the household is a team.")
h2("Keep the Rest of the House Easy to Tidy")
p(f"Chores go faster when everything has a home that a child can reach. Low bins and labels from our {a('toy-storage-ideas','toy storage ideas')} make \"put toys away\" a two-minute job, and our guides to {a('stuffed-animal-storage-ideas','stuffed animal storage')} and {a('lego-storage-ideas','LEGO storage')} cover the two biggest piles. A hook-and-cubby drop zone from our {a('mudroom-ideas','mudroom ideas')} gives coats, bags and shoes a place to land, and if the whole house needs a reset first, start with our {a('how-to-declutter-your-home','room-by-room decluttering guide')}.")
add('<!-- wp:paragraph {"className":"dsh-ai-note","fontSize":"small"} -->\n<p class="dsh-ai-note has-small-font-size"><em>How this page was made: researched and written with the help of AI tools, fact-checked against the sources linked above and published by Mohamed Elber. The chore charts were designed by Daily Space Hacks; icons are from Font Awesome Free (CC BY 4.0). The charts are free for personal and classroom use. See our <a href="https://dailyspacehacks.com/editorial-policy/">Editorial Policy</a>.</em></p>\n<!-- /wp:paragraph -->')
html = '\n\n'.join(out)
open('content.html', 'w').write(html)
print(len(html.encode()), 'bytes;', len(re.sub('<[^>]+>', ' ', html).split()), 'words;', html.lower().count('chore chart'), 'kw')
