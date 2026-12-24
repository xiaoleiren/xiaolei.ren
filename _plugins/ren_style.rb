# Site-owned style extension: keeps all al-folio runtime files in their upstream gems.
Jekyll::Hooks.register :site, :post_render do |site|
  stylesheet = "#{site.config['baseurl'].to_s.sub(%r{/$}, '')}/assets/css/ren.css"
  entries = site.pages + site.collections.values.flat_map(&:docs)
  entries.each do |entry|
    next unless entry.respond_to?(:output) && entry.respond_to?(:output=)
    next unless entry.output.is_a?(String) && entry.output.match?(%r{</head>}i)
    palette = 'must'
    is_home = entry.respond_to?(:url) && ['/', '/index.html'].include?(entry.url)
    is_research = entry.respond_to?(:url) && ["/research/", "/research/index.html"].include?(entry.url)
    entry.output = entry.output.sub(/<html\b/i, %(<html data-ren-palette="#{palette}" data-ren-home="#{is_home}" data-ren-research="#{is_research}"))
    unless entry.output.include?('rel="apple-touch-icon"')
      icon = "#{site.config['baseurl'].to_s.sub(%r{/$}, '')}/apple-touch-icon.png"
      entry.output = entry.output.sub(%r{</head>}i, %(<link rel="apple-touch-icon" sizes="180x180" href="#{icon}">\n</head>))
    end
    next if entry.output.include?(stylesheet)
    entry.output = entry.output.sub(%r{</head>}i, %(<link rel="stylesheet" href="#{stylesheet}">
</head>))
  end
end
