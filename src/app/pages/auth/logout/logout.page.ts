import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';
import { Component, OnInit } from '@angular/core';
import { CommonModule } from '@angular/common';
import { IonicModule } from '@ionic/angular';

@Component({
  selector: 'app-home',
  standalone: true,
  imports: [CommonModule, IonicModule],
  templateUrl: './logout.page.html',
  styleUrls: ['./logout.page.scss'],
})
export class LogoutPage implements OnInit {
  constructor(private http: HttpClient, private router: Router) {}

  ngOnInit() {}

  logout() {
    localStorage.removeItem('user');
    this.http.post('http://localhost:8080/snsu-sample/logout.php', {}).subscribe({
      next: (res: any) => {
        console.log('✅ Logout successful', res);
        alert('You have been logged out.');
        this.router.navigate(['/login']);
      },
      error: (err) => {
        console.error('❌ Logout error', err);
        alert('Logout failed. Check your backend connection.');
      },
    });
  }}
