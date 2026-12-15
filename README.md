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

## Add an offering

1. Copy `usnccm19.md` to a new Markdown file in the repository root.
2. Keep `offering: true`. Set a unique `title` for the navigation, the next
   `nav_order`, and a permalink such as `/workshop/`. Jekyll adds `/fm4ps`.
3. Update `code`, `course_title`, `course_date` (YYYY-MM-DD), `location`,
   `description`, and the course content. The homepage in `index.md` lists
   offerings automatically in navigation order.
4. Replace a dash in the sessions table when a resource is available. For
   local files, use Jekyll's `relative_url` filter, for example
   `[Slides]({{ '/assets/workshop/slides.pdf' | relative_url }})`.

The site uses Kevin Lin's [Just the Class](https://github.com/kevinlin1/just-the-class)
template and the [Just the Docs](https://github.com/just-the-docs/just-the-docs)
theme. The original [MIT license](LICENSE) applies.
