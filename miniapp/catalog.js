/* AFIYA — 120-item visual demo catalog. */
(() => {
  'use strict';

  const photos = [
    'https://images.unsplash.com/photo-1695381998456-7f5224741384?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1529626455594-4ff0802cfb7e?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1508214751196-bcfd4ca60f91?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1509631179647-0177331693ae?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1542068829-1115f7259450?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1515378791036-0648a3ef77b2?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1479936343636-73cdc5aae0c3?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1502865787650-3f8318917153?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1454023492550-5696f8ff10e1?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1544816155-12df9643f363?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1526178613658-3f1622045567?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1464983953574-0892a716854b?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1560347876-aeef00ee58a1?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1519125323398-675f0ddb6308?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1465101046530-73398c7f28ca?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1504257432389-52343af06ae3?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1468367873276-13b1c4145125?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1470337458703-46ad1756a187?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=900&q=82','https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=900&q=82'
  ];
  const collections = [
    { name: 'Classic Hijabs', slug: 'classic-hijabs', category: 'Hijoblar', material: 'Modal', styles: ['Classic', 'Soft drape', 'Essential'], price: 149000 },
    { name: 'Premium Hijabs', slug: 'premium-hijabs', category: 'Hijoblar', material: 'Premium modal', styles: ['Signature', 'Pearl edge', 'Soft touch'], price: 219000 },
    { name: 'Chiffon Hijabs', slug: 'chiffon-hijabs', category: 'Hijoblar', material: 'Chiffon', styles: ['Airy', 'Layered', 'Light drape'], price: 139000 },
    { name: 'Jersey Hijabs', slug: 'jersey-hijabs', category: 'Hijoblar', material: 'Cotton jersey', styles: ['Everyday stretch', 'Easy wrap', 'Soft knit'], price: 159000 },
    { name: 'Cotton Hijabs', slug: 'cotton-hijabs', category: 'Hijoblar', material: 'Cotton voile', styles: ['Breathable', 'Textured', 'Natural weave'], price: 129000 },
    { name: 'Satin Hijabs', slug: 'satin-hijabs', category: 'Hijoblar', material: 'Satin', styles: ['Lustre', 'Evening drape', 'Soft sheen'], price: 179000 },
    { name: 'Silk-Style Scarves', slug: 'silk-style-scarves', category: 'Sharf va ro‘mollar', material: 'Silk-touch satin', styles: ['Silk touch', 'Fluid drape', 'Polished edge'], price: 199000 },
    { name: 'Printed Hijabs', slug: 'printed-hijabs', category: 'Hijoblar', material: 'Printed chiffon', styles: ['Botanical print', 'Micro florals', 'Artful motif'], price: 189000 },
    { name: 'Turkish Hijabs', slug: 'turkish-hijabs', category: 'Hijoblar', material: 'Turkish viscose', styles: ['Istanbul weave', 'Turkish soft', 'Heritage drape'], price: 209000 },
    { name: 'Everyday Hijabs', slug: 'everyday-hijabs', category: 'Hijoblar', material: 'Viscose blend', styles: ['Daily comfort', 'Easy care', 'Lightweight'], price: 119000 },
    { name: 'Luxury Hijabs', slug: 'luxury-hijabs', category: 'Hijoblar', material: 'Silk-touch modal', styles: ['Luxe finish', 'Signature drape', 'Hand-finished'], price: 289000 },
    { name: 'Limited Collections', slug: 'limited-collections', category: 'Hijoblar', material: 'Limited-run blend', styles: ['Atelier edition', 'Seasonal', 'Limited print'], price: 259000 }
  ];
  const colors = [
    { name: 'Ivory', uz: 'Ivory', hex: '#eee8dc' },{ name: 'Sand Beige', uz: 'Qum bej', hex: '#d7c2a8' },{ name: 'Dusty Rose', uz: 'Chang pushti', hex: '#c99591' },{ name: 'Soft Mocha', uz: 'Yumshoq moka', hex: '#927763' },{ name: 'Olive Mist', uz: 'Zaytun', hex: '#a5a58b' },{ name: 'Midnight', uz: 'To‘q ko‘k', hex: '#34343c' },{ name: 'Cocoa', uz: 'Kakao', hex: '#694d40' },{ name: 'Lavender Grey', uz: 'Lavanda-kulrang', hex: '#aaa0ae' },{ name: 'Warm Taupe', uz: 'Iliq taupe', hex: '#b2a08c' },{ name: 'Soft Black', uz: 'Qora', hex: '#292725' }
  ];
  const patterns = ['soft plain','fine rib','tonal weave','botanical print','micro floral','soft stripe','marbled motif','textured plain','heritage pattern','contrast edge'];
  const names = ['Lina','Amira','Safiya','Noor','Yasmin','Ayla','Mariam','Zahra','Inaya','Hana','Samira','Amina','Leila','Nadia','Malika','Soraya','Farah','Dalia','Rania','Zoya'];
  const descriptions = ['Yumshoq tushimi va kundalik nafisligi bilan tanlangan.','Yengil qatlamlari bosh kiyimga chiroyli shakl beradi.','Nafas oluvchi teksturasi uzoq vaqt qulaylik yaratadi.','Muloyim jilo va silliq chet ishlovi bilan ajralib turadi.','Ranglarning sokin uyg‘unligi zamonaviy obrazni to‘ldiradi.','Mayin to‘qimasi va chiroyli drapirovkasi bilan sevimli tanlov.','Maxsus kolleksiya uchun puxta tanlangan mato va tus.','Sodda silueti kundalik va bayramona uslubga mos tushadi.','Nozik naqshi va yumshoq matosi bilan obrazga o‘ziga xoslik qo‘shadi.','Yengil va oson o‘raladigan, qulay parvarishli model.'];

  const products = collections.flatMap((collection, ci) => Array.from({ length: 10 }, (_, vi) => {
    const color = colors[(ci * 3 + vi) % colors.length];
    const pattern = patterns[(ci + vi * 2) % patterns.length];
    const style = collection.styles[vi % collection.styles.length];
    const stock = (ci + vi) % 17 === 0 ? 0 : 4 + ((ci * 5 + vi * 3) % 26);
    const offer = (ci * 10 + vi) % 11 === 0;
    return {
      id: ci * 10 + vi + 1,
      sku: `AF-${String(ci * 10 + vi + 1).padStart(4, '0')}`,
      name: `${names[(ci * 7 + vi) % names.length]} ${style} ${color.name} ${collection.name.replace(/s$/, '')}`,
      category: collection.category,slug: collection.slug,collection: collection.name,
      color: color.uz,colorName: color.name,colorHex: color.hex,
      material: collection.material,pattern,style,
      price: collection.price + (vi % 5) * 10000 + (ci % 3) * 5000,
      description: `${descriptions[(ci * 3 + vi) % descriptions.length]} ${collection.material} mato, ${pattern} tekstura.`,
      image: photos[(ci * 7 + vi * 3) % photos.length],imageSource: 'Reusable demo-photo library',
      available: stock > 0,availability: stock > 0 ? 'Mavjud' : 'Tugagan',stock,
      label: offer ? 'Maxsus narx' : (vi === 0 ? 'Yangi' : ((ci + vi) % 4 === 0 ? 'Tanlangan' : '')),
      tag: offer ? 'Maxsus narx' : (vi === 0 ? 'Yangi' : ((ci + vi) % 4 === 0 ? 'Tanlangan' : '')),
      featured: vi === 0 || (ci + vi) % 7 === 0,isNew: vi === 0 || ci === 11,bestSeller: (ci * 2 + vi) % 5 === 0,offer,
      photos: [photos[(ci * 7 + vi * 3) % photos.length]]
    };
  }));

  window.AFIYA_DEMO_PRODUCTS = products;
  window.AFIYA_DEMO_PHOTOS = photos;
  window.AFIYA_COLLECTIONS = collections.map(({ name, slug }) => ({ name, slug }));
  window.AFIYA_VALIDATE_CATALOG = function () {
    const required = ['id','name','category','color','material','price','description','image','available','stock','featured','isNew','bestSeller','offer'];
    const ids = new Set();
    const problems = [];
    products.forEach((product, index) => {
      required.forEach(key => { if (product[key] === undefined || product[key] === null || product[key] === '') problems.push(`Row ${index + 1}: missing ${key}`); });
      if (ids.has(product.id)) problems.push(`Duplicate ID ${product.id}`);
      ids.add(product.id);
      if (typeof product.price !== 'number' || product.price <= 0) problems.push(`Invalid price at ID ${product.id}`);
      if (!/^https:\/\/images\.unsplash\.com\//.test(product.image)) problems.push(`Invalid image at ID ${product.id}`);
    });
    return { count: products.length, uniqueIds: ids.size, problems };
  };

  let loadPromise;
  window.AFIYA_LOAD_UPLOADED_HIJABS = function () {
    if (loadPromise) return loadPromise;
    loadPromise = (async () => {
      const ensureZip = () => new Promise((resolve, reject) => {
        if (window.JSZip) return resolve(window.JSZip);
        const script = document.createElement('script');script.src='https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js';
        script.onload = () => window.JSZip ? resolve(window.JSZip) : reject(new Error('ZIP library did not initialize'));
        script.onerror = () => reject(new Error('Could not load ZIP library'));
        document.head.appendChild(script);
      });
      const JSZip = await ensureZip();
      const response = await fetch('https://raw.githubusercontent.com/xeker001/Newcafe/main/AFIYA_25_Hijab_Images.zip', { cache: 'force-cache' });
      if (!response.ok) throw new Error(`Image archive request failed (${response.status})`);
      const zip = await JSZip.loadAsync(await response.arrayBuffer());
      const files = Object.values(zip.files).filter(file => !file.dir && /\.(?:png|jpe?g|webp)$/i.test(file.name)).sort((a,b)=>a.name.localeCompare(b.name,undefined,{numeric:true}));
      const hijabs = products.filter(product => product.category === 'Hijoblar');
      const count = Math.min(25,files.length,hijabs.length);
      for (let index=0;index<count;index+=1){const blob=await files[index].async('blob');const url=URL.createObjectURL(blob);hijabs[index].image=url;hijabs[index].photos=[url];hijabs[index].imageSource='AFIYA uploaded image';hijabs[index].originalImagePath=files[index].name;}
      if(files.length!==25) console.warn(`Expected 25 uploaded images; found ${files.length}.`);
      const paths=files.slice(0,count).map(file=>file.name);
      window.dispatchEvent(new CustomEvent('afiya:uploaded-images-ready',{detail:{count,paths}}));
      return {count,paths};
    })().catch(error => {loadPromise=null;console.error('AFIYA uploaded image archive could not be loaded:',error);window.dispatchEvent(new CustomEvent('afiya:uploaded-images-error',{detail:{message:error.message}}));return {count:0,error:error.message};});
    return loadPromise;
  };

  // Repair missing desktop navigation behavior and expose the search panel even
  // when the original inline stylesheet omitted it.
  if (typeof document !== 'undefined') {
    const style = document.createElement('style');
    style.textContent = '.searchbar{display:none;position:absolute;left:0;right:0;top:100%;padding:10px 18px;background:#fffdf9;box-shadow:0 10px 22px #593b2c18}.searchbar.open{display:block}.searchbar input{width:100%;padding:11px;border:1px solid #eadfd4}.header{position:sticky}.nav{position:relative}';
    document.head.appendChild(style);
    document.addEventListener('DOMContentLoaded', () => {
      document.querySelectorAll('[data-collection]').forEach(button => {
        if (button.dataset.afiyaPatched) return;
        button.dataset.afiyaaPatched='1';
      });
      const nav = document.querySelector('#navLinks');
      if (nav && !nav.dataset.afiyaNavPatched) {
        nav.dataset.afiyaNavPatched='1';
        nav.addEventListener('click', event => {
          const button = event.target.closest('[data-collection]');
          if (!button) return;
          const catalog = document.querySelector('#catalog');
          const filterButton = [...document.querySelectorAll('.filter')].find(item => item.dataset.collection === button.dataset.collection);
          if (filterButton) filterButton.click(); else catalog?.scrollIntoView({behavior:'smooth'});
        });
      }
      document.querySelectorAll('footer [data-filter]').forEach(button => {
        button.addEventListener('click', event => {
          event.preventDefault();
          const filterButton = [...document.querySelectorAll('.filter')].find(item => item.dataset.collection === button.dataset.filter);
          if (filterButton) filterButton.click(); else document.querySelector('#catalog')?.scrollIntoView({behavior:'smooth'});
        });
      });
    });
  }
})();
