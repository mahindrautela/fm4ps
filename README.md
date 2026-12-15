# Foundation Models for Physical Systems (FM4PS)

This Jekyll site collects Mahindra Rautela's course offerings at
[mahindrautela.github.io/fm4ps/](https://mahindrautela.github.io/fm4ps/).
The first offering is [USNCCM19 short course SC-01](https://usnccm19.usacm.org/short-courses).

## Preview locally

From the repository root, with Ruby 3.3 and Bundler on your path, run

```sh
bundle install
bundle exec jekyll build
bundle exec jekyll serve --host 127.0.0.1 --port 4000
```

Open [the local homepage](http://127.0.0.1:4000/fm4ps/). Jekyll reads the
base path from `_config.yml` and downloads the pinned theme from GitHub.
Restart the server after changing the configuration.

## Update the USNCCM19 outline

Edit [course-plan.docx](assets/usnccm19/course-plan.docx) in this repository.
The course page offers this same file for download. Keep each lecture heading
in its own paragraph, such as `Lecture-1: Introduction`, and number lectures
consecutively. Put topics and paper links underneath. A link may follow its
topic on the next line. Use `Slides` or `Colab` followed by an HTTPS link
on a separate line to add materials.

Run `python3 _scripts/sync_course_plan.py` before previewing to refresh the
table. Commit the Word file and generated `_data/usnccm19_plan.json` together.
If you push just the Word file to `main`, the course plan workflow generates
and commits the table data and requests a Pages rebuild. Pull that commit
before your next edit. Changes to a separate copy in Documents do not sync.

The generator shortens some topic labels for the web and uses direct paper
links where possible. The original conference citations remain available
in `_data/usnccm19_papers.yml` for reference.

## Add an offering

1. Copy `usnccm19.md` to a new Markdown file in the repository root.
2. Keep `offering: true`. Set a unique `title` for the navigation, the next
   `nav_order`, and a permalink such as `/workshop/`. Jekyll adds `/fm4ps`.
3. Update `code`, `course_title`, `course_date` (YYYY-MM-DD), `location`,
   `description`, and the course content. The homepage in `index.md` lists
   offerings automatically in navigation order.
4. Give the offering its own `course_plan` file and table data, or replace the
   plan link and table with the new offering's outline. Use Jekyll's
   `relative_url` filter for local files.

The site uses Kevin Lin's [Just the Class](https://github.com/kevinlin1/just-the-class)
template and the [Just the Docs](https://github.com/just-the-docs/just-the-docs)
theme. The original [MIT license](LICENSE) applies.
