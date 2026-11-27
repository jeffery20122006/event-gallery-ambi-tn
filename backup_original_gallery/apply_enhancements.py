import re

def update_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update filter matching logic
    old_cat_filter = "const matchCategory = (currentCategory === 'ALL' || album.category.toLowerCase() === currentCategory.toLowerCase());"
    new_cat_filter = """const matchCategory = (
            currentCategory === 'ALL' || 
            album.category.toLowerCase() === currentCategory.toLowerCase() ||
            (currentCategory.toLowerCase() === 'academic events' && (album.category.toLowerCase() === 'conferences' || album.category.toLowerCase() === 'workshops'))
          );"""
    if old_cat_filter in content:
        content = content.replace(old_cat_filter, new_cat_filter)

    # 2. Update search matching logic
    old_search = "(album.location && album.location.toLowerCase().includes(currentSearch.toLowerCase()))"
    new_search = """(album.location && album.location.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.organizer && album.organizer.toLowerCase().includes(currentSearch.toLowerCase())) ||
            (album.topics && album.topics.some(t => t.toLowerCase().includes(currentSearch.toLowerCase())))"""
    if old_search in content:
        content = content.replace(old_search, new_search)

    # 3. Enhance Hero secondary button
    old_hero_btn = """                <a class="btn-secondary" href="${album.driveUrl}" target="_blank" rel="noopener noreferrer">
                  <svg class="btn-icon" viewBox="0 0 24 24"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Google Drive Cloud Album</span>
                </a>"""

    new_hero_btn = """                ${(function(){
                  const isDrive = (album.driveUrl && album.driveUrl.indexOf('drive.google.com') !== -1);
                  const btnLabel = isDrive ? 'Google Drive Cloud Album' : 'Details & Registration';
                  const iconPath = isDrive 
                    ? 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z' 
                    : 'M19 19H5V5h7V3H5c-1.11 0-2-.9-2-2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z';
                  return `<a class="btn-secondary" href="${album.driveUrl}" target="_blank" rel="noopener noreferrer">
                    <svg class="btn-icon" viewBox="0 0 24 24"><path d="${iconPath}"/></svg>
                    <span>${btnLabel}</span>
                  </a>`;
                })()}"""
    if old_hero_btn in content:
        content = content.replace(old_hero_btn, new_hero_btn)

    # 4. Enhance Card Footer Drive button
    old_card_btn = """                <a class="album-btn-drive" href="${album.driveUrl}" target="_blank" rel="noopener noreferrer" title="Direct Google Drive Folder">
                  <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z"/></svg>
                  <span>Drive</span>
                </a>"""

    new_card_btn = """                ${(function(){
                  const isDrive = (album.driveUrl && album.driveUrl.indexOf('drive.google.com') !== -1);
                  const btnTitle = isDrive ? 'Direct Google Drive Folder' : 'Event Details & Registration';
                  const btnText = isDrive ? 'Drive' : 'Details & Reg';
                  const iconPath = isDrive 
                    ? 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z' 
                    : 'M19 19H5V5h7V3H5c-1.11 0-2-.9-2-2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z';
                  return `<a class="album-btn-drive" href="${album.driveUrl}" target="_blank" rel="noopener noreferrer" title="${btnTitle}">
                    <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="${iconPath}"/></svg>
                    <span>${btnText}</span>
                  </a>`;
                })()}"""
    if old_card_btn in content:
        content = content.replace(old_card_btn, new_card_btn)

    # 5. Enhance modal drive button
    old_modal_drive = "document.getElementById('modal-drive-btn').href = album.driveUrl;"
    new_modal_drive = """const mDriveBtn = document.getElementById('modal-drive-btn');
        if (mDriveBtn) {
          const isDriveModal = (album.driveUrl && album.driveUrl.indexOf('drive.google.com') !== -1);
          mDriveBtn.href = album.driveUrl;
          mDriveBtn.title = isDriveModal ? 'Open Google Drive Folder' : 'Open Details & Registration';
          const iconPath = isDriveModal 
            ? 'M19.35 10.04C18.67 6.59 15.64 4 12 4 9.11 4 6.6 5.64 5.35 8.04 2.34 8.36 0 10.91 0 14c0 3.31 2.69 6 6 6h13c2.76 0 5-2.24 5-5 0-2.64-2.05-4.78-4.65-4.96zM17 13l-5 5-5-5h3V9h4v4h3z' 
            : 'M19 19H5V5h7V3H5c-1.11 0-2-.9-2-2v14c0 1.1.89 2 2 2h14c1.1 0 2-.9 2-2v-7h-2v7zM14 3v2h3.59l-9.83 9.83 1.41 1.41L19 6.41V10h2V3h-7z';
          mDriveBtn.innerHTML = `
            <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
              <path d="${iconPath}"/>
            </svg>
            <span>${isDriveModal ? 'Google Drive Folder' : 'Details & Registration'}</span>
          `;
        }"""
    if old_modal_drive in content:
        content = content.replace(old_modal_drive, new_modal_drive)

    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {filepath} successfully!")

update_file('index.html')
update_file('wix-embed-section.html')
