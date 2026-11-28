const contents = document.querySelector('.toc');
const list = contents.querySelector('ol');
for (const heading of document.querySelectorAll('main h2[id]')) {
  const item = document.createElement('li');
  const link = document.createElement('a');
  link.href = '#' + encodeURIComponent(heading.id);
  link.textContent = heading.textContent;
  item.append(link);
  list.append(item);
}
contents.hidden = !list.children.length;
