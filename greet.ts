// TypeScript runs directly with Node.js (type annotations are stripped at run time).

interface Person {
  name: string;
  languages: string[];
}

function greet(person: Person): string {
  const list = person.languages.join(", ");
  return `Hi ${person.name}! You write ${list}.`;
}

const me: Person = { name: "Cove user", languages: ["TypeScript", "Python"] };
console.log(greet(me));
