# Export Jekyll front matter using only Ruby standard libraries.
require 'yaml'
require 'json'
require 'date'
root = File.expand_path('..', __dir__)
result = {}
%w[_pages _portfolio _publications _teaching _talks _posts].each do |folder|
  result[folder] = Dir.glob(File.join(root, folder, '*')).select { |p| File.file?(p) }.map do |path|
    text = File.read(path)
    next unless text.start_with?("---")
    fields = YAML.safe_load(text.split(/^---\s*$/, 3)[1], permitted_classes: [Date, Time], aliases: true) || {}
    fields.merge('source_path' => path.delete_prefix(root + '/'), 'key' => File.basename(path, File.extname(path)))
  end.compact
end
puts JSON.generate(result)
