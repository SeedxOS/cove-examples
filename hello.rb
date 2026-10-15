# A first Ruby script. Run it with: ruby hello.rb
# Or start an interactive prompt with: irb

def greet(name)
  "Hello, #{name}!"
end

languages = ["Ruby", "PHP", "Python", "JavaScript", "Lua"]

puts greet("Ruby on Cove")
languages.each_with_index do |language, index|
  puts "#{index + 1}. #{language}"
end

squares = (1..5).map { |n| n * n }
puts "Squares: #{squares.join(', ')}"
puts "Ruby #{RUBY_VERSION}"
