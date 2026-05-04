export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body style={{ fontFamily: 'Arial, sans-serif', background: '#0a0a0a', color: '#fff' }}>{children}</body>
    </html>
  );
}
